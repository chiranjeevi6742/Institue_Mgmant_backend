from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel
import razorpay
import os
import hmac
import hashlib
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

# Initialize Router
router = APIRouter(prefix="/payments", tags=["payments"])

# Environment Variables
RAZORPAY_KEY_ID = os.getenv("RAZORPAY_KEY_ID")
RAZORPAY_KEY_SECRET = os.getenv("RAZORPAY_KEY_SECRET")


SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_KEY")

# Initialize Clients
try:
    razorpay_client = razorpay.Client(auth=(RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET))
except:
    print("Razorpay keys missing")
    razorpay_client = None

try:
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)
except:
    print("Supabase Config Missing")
    supabase = None

# Request Models
class OrderRequest(BaseModel):
    amount: int
    currency: str = "INR"

class PaymentVerificationRequest(BaseModel):
    razorpay_order_id: str
    razorpay_payment_id: str
    razorpay_signature: str
    user_id: str # The user ID to upgrade

# --- Endpoints ---

@router.post("/create-order")
async def create_order(request: OrderRequest):
    if not razorpay_client:
        raise HTTPException(status_code=500, detail="Razorpay not configured")
    
    try:
        data = {
            "amount": request.amount, # Amount in paise (100 paise = 1 INR)
            "currency": request.currency,
            "receipt": "receipt_order_123", # Dynamic receipt IDs can be added logic later
            "payment_capture": 1 
        }
        order = razorpay_client.order.create(data=data)
        return {
            "id": order["id"],
            "amount": order["amount"],
            "currency": order["currency"],
            "key_id": RAZORPAY_KEY_ID
        }
    except Exception as e:
        print(f"Error creating order: {e}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/verify-payment")
async def verify_payment(data: PaymentVerificationRequest):
    if not razorpay_client:
        raise HTTPException(status_code=500, detail="Razorpay not configured")
    
    # 1. Verify Signature
    try:
        # Construct the string required for verification
        msg = f"{data.razorpay_order_id}|{data.razorpay_payment_id}"
        
        # Verify
        generated_signature = hmac.new(
            RAZORPAY_KEY_SECRET.encode(),
            msg.encode(),
            hashlib.sha256
        ).hexdigest()
        
        if generated_signature != data.razorpay_signature:
             raise HTTPException(status_code=400, detail="Invalid Signature")
             
    except Exception as e:
        raise HTTPException(status_code=400, detail="Verification Failed")

    # 2. Upgrade User in DB
    try:
        print(f"DEBUG: Attempting to upgrade user {data.user_id}")
        if supabase:
            # Check if using placeholder key
            if "YOUR_SUPABASE_SERVICE_ROLE_KEY" in SUPABASE_SERVICE_KEY:
                print("ERROR: Supabase Service Key is not set in .env! Skipping DB update.")
                return {"status": "success", "message": "Payment Verified (Skipped DB - Key Missing)"}

            profile_res = supabase.table("profiles").select("school_id").eq("id", data.user_id).execute()
            
            if profile_res.data and len(profile_res.data) > 0:
                school_id = profile_res.data[0]['school_id']
                payload = {
                    "school_id": school_id,
                    "plan_type": "pro",
                    "status": "active",
                }
                print(f"DEBUG: Upserting subscription for school {school_id}")
                supabase.table("school_subscriptions").upsert(payload).execute()
                return {"status": "success", "message": "Subscription Upgraded"}
            else:
                print("DEBUG: Profile not found for user")
                return {"status": "error", "message": "Profile not found"}
        else:
             print("DEBUG: Supabase client is None")
             return {"status": "success", "message": "Verified (DB Update Skipped - No connection)"}

    except Exception as e:
        print(f"CRITICAL DB ERROR: {e}")
        import traceback
        traceback.print_exc()
        # Return success so the User isn't stuck efficiently, but warn
        return {"status": "partial_success", "message": "Payment verified but subscription update failed (Check Server Logs)."}


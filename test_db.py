import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv("backend/.env")

URL = os.getenv("SUPABASE_URL")
KEY = os.getenv("SUPABASE_SERVICE_KEY")

print(f"URL: {URL}")
print(f"KEY: {KEY[:10]}...{KEY[-5:]} (Length: {len(KEY)})")

if "YOUR_SUPABASE" in KEY:
    print("ERROR: Placeholder key detected!")
    exit(1)

try:
    supabase: Client = create_client(URL, KEY)
    print("Client initialized.")
    
    # 1. Test Auth (Service Role should be able to list users or just check health)
    # Service key allows bypassing RLS, let's try to select from profiles
    print("Attempting to select from 'profiles'...")
    res = supabase.table("profiles").select("count", count="exact").execute()
    print(f"Profiles Count Result: {res}")
    
    # 2. Test School Subscriptions Table Existence
    print("Attempting to select from 'school_subscriptions'...")
    res_sub = supabase.table("school_subscriptions").select("*").limit(1).execute()
    print(f"Subscriptions Table Result: {res_sub}")
    
    # 3. Test Insert/Upsert (Permissions)
    # We won't actually insert garbage, just checking if select worked means table exists.
    
    print("DB Connection & Table Check: SUCCESS")

except Exception as e:
    print(f"FAILED: {e}")
    import traceback
    traceback.print_exc()

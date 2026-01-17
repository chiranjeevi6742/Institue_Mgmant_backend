import razorpay
import sys

def test(id_val, secret_val, label):
    print(f"--- TEST {label} ---")
    print(f"ID: {id_val}")
    print(f"SECRET: {secret_val}")
    try:
        c = razorpay.Client(auth=(id_val, secret_val))
        c.order.create(data={"amount": 100, "currency": "INR"})
        print("RESULT: SUCCESS")
        return True
    except Exception as e:
        print(f"RESULT: FAILED ({e})")
        return False

base_id = "rzp_test_RzmqZB0fX8LGW9"

# Variations of Secret
v_secret_l = "7lG3a5zyrGbgnPdPs6IdoK4r" # Lowercase L
v_secret_1 = "71G3a5zyrGbgnPdPs6IdoK4r" # Number 1
v_secret_I = "7IG3a5zyrGbgnPdPs6IdoK4r" # Capital I

if test(base_id, v_secret_l, "Lowercase L"): sys.exit(0)
if test(base_id, v_secret_1, "Number 1"): sys.exit(0)
if test(base_id, v_secret_I, "Capital I"): sys.exit(0)

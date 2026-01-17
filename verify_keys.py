import razorpay
import os

# TRY 1: As typed
ID = "rzp_test_RzmqZB0fX8LGW9"
SECRET = "7lG3a5zyrGbgnPdPs6IdoK4r" 

print(f"Testing ID={ID}, SECRET={SECRET}")
try:
    c = razorpay.Client(auth=(ID, SECRET))
    c.order.create(data={"amount": 100, "currency": "INR"})
    print("SUCCESS: Default worked")
except Exception as e:
    print(f"FAILED: {e}")

# TRY 2: Maybe it's a number 1?
SECRET_VAR_1 = "71G3a5zyrGbgnPdPs6IdoK4r"
print(f"Testing ID={ID}, SECRET={SECRET_VAR_1}")
try:
    c = razorpay.Client(auth=(ID, SECRET_VAR_1))
    c.order.create(data={"amount": 100, "currency": "INR"})
    print("SUCCESS: Number 1 worked")
except Exception as e:
    print(f"FAILED: {e}")

# TRY 3: Maybe it's a capital I?
SECRET_VAR_I = "7IG3a5zyrGbgnPdPs6IdoK4r"
print(f"Testing ID={ID}, SECRET={SECRET_VAR_I}")
try:
    c = razorpay.Client(auth=(ID, SECRET_VAR_I))
    c.order.create(data={"amount": 100, "currency": "INR"})
    print("SUCCESS: Capital I worked")
except Exception as e:
    print(f"FAILED: {e}")

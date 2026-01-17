import razorpay
try:
    c = razorpay.Client(auth=("rzp_test_RzmqZB0fX8LGW9", "71G3a5zyrGbgnPdPs6IdoK4r"))
    c.order.create(data={"amount": 100, "currency": "INR"})
    print("CONFIRMED: Number 1 IS CORRECT")
except:
    print("CONFIRMED: Number 1 FAILED")

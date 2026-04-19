num=10
try:
    a=num/0
except Exception as e:
    print(e)
finally:
    print("This is block is executed compulsory")


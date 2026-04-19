# SUM OF FIRST N NATURAL NUMBERS
# n=int(input("Enter the number"))
# s=sum(i for i in range(n) )
# print("Sum of {} Natural numbers is {}".format(n,s))

# SUM OF SQURES OF  FIRST N NATURAL NUMBERS
# n=int(input("Enter the number: "))
# s=sum(i*i for i in range(n) )
# print("Sum of {} Natural numbers is {}".format(n,s))

# SUM OF FIRST N even NUMBERS
n=int(input("Enter the number"))
s=sum(i for i in range(n) if n%2==0)
print("Sum of {} Even numbers is {}".format(n,s))

# DOT PRODUCT OF TWO LISTS
# xvec = [10, 20, 30]
# yvec = [7, 5, 3]
# dp=sum(x*y for x,y in zip(xvec, yvec))   
# print(dp)

# UNIQUE WORDS IN THE TEXT
# text="Hello guys welcome to world of python python"
# words=set(text.split(" "))
# print(words)

# graduates={
#     "Amol":20,
#     "Ramesh":40,
#     "Hobanna":50
# }

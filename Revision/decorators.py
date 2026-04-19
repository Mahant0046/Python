def div(a,b):
    print("Hi from :" ,__name__)
    print(a/b)

def smartdiv(fundiv):

    def inner(a,b):
        if a<b:
            a,b=b,a
        return fundiv(a,b)
    return inner

sdiv=smartdiv(div)

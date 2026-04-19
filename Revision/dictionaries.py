d={
"Yash":{
        "Googly":"Sharath",
        "KGF":"Rocky",
        "Kirataka":"Gooli"
    },
"Prabhas":"SALAAR",
"Rishab shetty":"KANTARA",
}

d.update({"Prabhas":"SALAAR-2"})
for i in d:
    print(i," : ",d[i])
# print(d.items())
# print(d.keys())
# print(d.values())
del d["Yash"]

# s={1,2,4,6,7,8,3,9,5}
# a={1,2,3,45}
# print(s)

# 1)
# dictionary={
#     "Hello":"Namaskara",
#     "How are you":"Hegiddira",
#     "Thanks":"Dhanywadagalu"
# }

# text=input("Enter word:")
# print("Meaning of the word",text," in kannada is", dictionary.get(text))

# 2)
# s=set({})
# for i in range(8):
#     a=input("Enter a number: ")
#     s.add(a)
# print(s)

# 3)
# s={}
# for i in range(3):
#     name=input("Enter your name: ")
#     lang=input("Enter your favorite language: ")
#     s[name]=lang
# print(s)

# 4)
# tupel= [8, 7, 12, "Harry",[1,2]]
# tupel[4][1]=3
# print(tupel)


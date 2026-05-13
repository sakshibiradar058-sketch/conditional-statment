# you need design a portal for pune RTO check user age eligibility user age is above 18 and below 75 then he eligible for applying RTO licence display apropreate msg to user as per age criteria foe less age display wait --years age is above 75 then display you are age bar other wise welcome to pune RTO portal

# age = int(input("Enter your age:"))

# if  18 <= age  and age  <75 :
#     print("your eligible to drive")
# elif age<18:
#     print("wait for few years")    
# else :
#     print("your age bar")    
    
    #there are three student jay ,viru ,and babber, design a system which checks their age and display who is older among them
    
jay = int(input("Enter jay age:"))
viru = int(input("Enter viru age:"))
babber = int(input("Enter babber age:"))
if jay > viru and jay > babber:
    print("jay is older")
elif viru > jay and viru > babber:
    print("viru is older")
elif babber > jay and babber > viru:
    print("babber is older")
else:
    print("same age")    
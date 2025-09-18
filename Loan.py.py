import re
name=input("Enter your name: ")
print("Welcome",name)
age=int(input("Enter your age: "))
if(age>=18 and age<=59):
    sal=int(input("Enter your sallary: "))
    if(sal>=25000):
        pan=input("Enter your pancard number: ")
        pan_pattern= r'^[A-Z]{5}[0-9]{4}[A-Z]'
        if re.match(pan_pattern, pan):
            aaddaar=input("Enter your adar numbe: ")
            if(aaddaar.isdigit() and len(aaddaar)==12):
                print("Congratulation you eligible for loan: ",name)
            else:
                print("Sorry you are not eligible for loan bacause you have no adar")
        else:
            print("Sorry you are not eligible for loan bacause you have no pan card")
    else:
        print("Sorry you are not eligible for loan bacause you sallary less then 25000")
else:
    print("Sorry you are not eligible for loan bacause you age less the 18 year or 60 more")

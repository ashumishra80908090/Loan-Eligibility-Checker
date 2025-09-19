import re
name=input("Enter your name: ")
print("Welcome",name)
age=int(input("Enter your age: "))
if(age>=18 and age<=59):
    sal=int(input("Enter your salary: "))
    if(sal>=25000):
        pan=input("Enter your pancard number: ")
        pan_pattern= r'^[A-Z]{5}[0-9]{4}[A-Z]$'
        if re.match(pan_pattern, pan):
            aadhar=input("Enter your Aadhar number: ")
            if(aadhar.isdigit() and len(aadhar)==12):
                print("Congratulations, you are eligible for loan: ",name)
            else:
                print("Sorry you are not eligible for loan because you don't have a valid Aadhar")
        else:
            print("Sorry you are not eligible for loan because you don't have a valid Pan")
    else:
        print("Sorry you are not eligible for loan because your salary is less than 25000")
else:
    print("Your age is less than 18 years or more than 59 years")


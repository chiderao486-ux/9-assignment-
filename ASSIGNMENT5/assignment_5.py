name = input("enter applicant's name:")
gender = input("enter gender(male/female):")
age = int(input("enter your age:"))

if age < 18 or age >50:
    print("Not eligible")
else:
    if gender == "male":
         if age < 25:
             print("Customer care department")
         elif age < 45:
             print("Engineering department")
         else:
             print("Security department")
    
    elif gender == "female":
        if age < 31:
            print("Customer care department")
        else:
            print("Admin department")
    else:
        print("invalid gender")
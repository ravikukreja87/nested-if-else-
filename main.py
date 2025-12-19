student=input("Do you have a medical condition (y/n) : ")

if student=="y":
    print ("You can take the exam")

else:
    attendance=int(input("Tell your attendance(Please enter in only in digits) : "))
    if  attendance>75 :
        print("You can give the exam")
    else:
        print("You cannot give the exam")

 
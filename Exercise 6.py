password="123456"
i=5
while i>0:
    attempt=input("\nEnter your password: ")
    if attempt == password:
        print("Welcome to My Heart!!")
        break;
    else:
        i-=1
        print("Your Password is Incorrect." "you have remaining",)

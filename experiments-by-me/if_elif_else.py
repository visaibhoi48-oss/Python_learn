a = int(input("enter your age : "))
print(type(a))
if a == 0:
        print("\nwelcome to the world")
elif a > 0: 
        print("\nso you are", a , "years old then\n")
elif a < 0:
        print("\nOh...\ni will wait for you to be born then.\n")
elif a == 100:
        print("\ncongratulations on your 100th birthday\n")
else :
        print("\nplease think again before answering")
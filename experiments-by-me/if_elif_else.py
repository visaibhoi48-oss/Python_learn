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
elif a == 18:
        print("\ncongratulations on your 18th birthday\n")
        msg = input("what gift do you want for your birthday : ")
        print("\nso you want", msg , "for your birthday\n")
elif a == 50:
        print("\nso you are 50 years old then\n")
else :
        print("\nplease think again before answering")
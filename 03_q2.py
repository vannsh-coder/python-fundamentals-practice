s1 = int(input("Enter your marks here for subject 1: "))
s2 = int(input("Enter your marks here for subject 2: "))
s3 = int(input("Enter your marks here for subject 3: "))

total_percentage = 100*(s1+s2+s3)//300
if (total_percentage>40 and s1>33 and s2>33 and s3>33):
    print("You have passed, Congratulations!", total_percentage)

else:
    print("You have failed", total_percentage)
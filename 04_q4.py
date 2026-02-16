c1 = "Kill yourself"
c2 = "Die"
c3 = "Nigger"

review = (input("Enter your message:"))

if (c1 in review) or (c2 in review) or (c3 in review):
 print("This review is a spam")

else:
 print("review is valid")
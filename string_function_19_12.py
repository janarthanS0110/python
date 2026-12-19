#STRING FUNCTION PRACTICE
#Count each character in a string
a = "janarthan"
b={}
for i in a:               #dictionary comprehension
    if i not in b:        #b={i : a.count(i) for i in a if i not in b}
        b[i]=a.count(i)
print(b) 
#-----------------------------------------------------------
# Remove duplicates without using set
a = "janarthan"
b = []
[b.append(i) for i in a if i not in b]
print(b)
#---------------------------------------------------------------
#Strong password or Weak password
Password = input("enter the password") 
Upper = False
lower = False
digit = False

for i in Password:
   if i.isupper():
       Upper=True
   elif i.islower():
       lower=True
   elif  i.isdigit():
       digit = True

if len(Password)>= 8 and Upper and lower and digit:
    print("Strong password")
else:
     print("week password")
    
     #-------------------------------------------------------------------
#email check

email = input("enter you email:") .lower() .strip() 

if email.endswith(".com") and "@" in email and email.count("@") == 1:
     print("valid email")
else:
     print("in valid email")
     
#--------------------------------------------------------------------
#word counter

word = "welcome to dark world"
b={}
c=word.split()

for i in c:
    if i in b:
        b[i] += 1
    else:
        b[i] =1
print(b)

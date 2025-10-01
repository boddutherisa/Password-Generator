#password Generator
import random
print("Welcome to the password Generator!")
letters=['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V',
         'W','X','Y','Z','a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r',
         's','t','u','v','w','x','y','z']
numbers=['1','2','3','4','5','6','7','8','9','0']
special_symbol=['+','!','@','#','$','%','^','&','*','(',')']
characters=int(input("Enetr number of characters:"))
digits=int(input("Enetr number of digits:"))
symbols=int(input("Enetr number of symbols:"))
password_list=[]
for i in range(0,characters):
    r1=random.choice(letters)
    password_list+=r1    
for j in range(0,digits):
    r2=random.choice(numbers)
    password_list+=r2
for k in range(0,symbols):
    r3=random.choice(special_symbol)    
    password_list+=r3  
#print(password_list)   example:['a','A','r','2','3','@','#'] 
random.shuffle(password_list) 
#print(password_list) example:['2','A','@','a','#','3','r']
password=""
for l in password_list:
    password+=l
print(f"The required password is {password}")    
print("Thank You!")
 

        
    
 


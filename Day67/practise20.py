#1.Armstrong number
num = int(input("Enter a number: "))
temp=num
total=0
while temp>0:
    digit=temp%10
    total+=digit**3
    temp//=10
if total==num:
    print("Armstrong")
else:
    print("Not Armstrong")


print("\nPattern:")
for i in range(1,6):
    print("*"*i)
    
    
n=int(input("enter a number:"))
fact=1
i=1
while i<=n:
    fact*=i
    i+=1
print(f"factorial of {n} is {fact}")




    
    
    
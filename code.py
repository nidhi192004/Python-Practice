# a=int(input("Enter your Number:"))
# b=int(input("Enter your Number:"))
# print(a+b)

# a=int(input("Enter your Number:"))
# b=int(input("Enter your Number:"))
# a,b=b,a
# print(a,b)

# a=int(input("Enter your number:"))
# if a%2==0:
#     print("Even")
# else:
#     print("odd")   


# a=int(input("enter your number:"))
# if a>0:
#     print("positive")
# elif a<0:
#     print("Negative")
# else:
#     print("zero")

# a=int(input("enter your number:"))
# b=int(input("enter your number:"))
# c=int(input("enter your number:"))
# if a>=b and a>=c:
#     print(a)
# elif b>=a and b>=c:
#     print(b)
# else:
#     print(c)    


# year =int(input("enter your year:"))
# if year % 400 == 0 or year%4==0 and year%100!=0:
#     print("Is a leap year")
# else:
#     print("Not a leap year")


# a=int(input("enter your number:"))
# b=int(input("enter your number:"))
# op  = input()
# if op=="+":
#     print(a+b)
# elif op=="-":
#     print(a-b)
# elif op=="*":
#     print(a*b)
# elif op== "/":
#     print(a/b)
# else:
#     print("invalid operation")



# N=int(input())
# sum=0
# for i in range(1,N+1):
#     sum=sum+i
# print(sum)


# n=int(input())
# for i in range(1,11):
#     print(n,"X", i,"=",n*i)




# n= int(input("Enter your number:"))
# count=0
# while n>0:
#     count+=1
#     n = n //10
# print(count)



# n=int(input("Enter a number:"))
# sum=0
# while n>0:
#     digit=n%10
#     sum=sum+digit
#     n=n//10
# print(sum)


# n=int(input("Enter a number:"))
# reverse=0
# while n>0:
#     digit=n%10
#     reverse= reverse*10+digit
#     n=n//10
# print(reverse)



# n=int(input("Enter a number:"))
# original=n
# reverse=0
# while n>0:
#     digit=n%10
#     reverse=reverse*10+digit
#     n=n//10
# if original== reverse:
#     print("Is a palindrome")
# else:
#     print("Is not a palindrome")



# n=int(input("Enter your number:"))
# original=n
# sum=0
# while n>0:
#     digit = n%10
#     sum=sum+(digit**3)
#     n=n//10
# if original==sum:
#     print("Armstrong number")
# else:
#     print("not an armstrong number")



# n=int(input("Enter your number:"))
# count=0
# for i in range(1,n+1):
#     if n%i==0:
#         count+=1
# for count == 2:
#     print("prime")



n=int(input("Enter your number:"))
a=0
b=1
for i in range(n):
    c=a+b
    a=b
    b=c

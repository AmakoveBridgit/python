# functions with paremeters

def greet(name):
    print("Hi",name)
    print("Good Morning",name)

greet("Chris")
greet("Lewis")   


def add(num1,num2):
    sum=num1+num2
    print("The sum is",sum)

add(num1=30,num2=50)    
add(num1=30,num2=70)


def odd_numbers():
    for num in range(20,50):
        if num%2==0:
            print("The even number is",num)
        else:
            print("odd")

odd_numbers()
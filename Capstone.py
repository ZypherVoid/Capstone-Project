from turtle import * 
from random import *



def greet():
    print("Hello")
    print("I am Capstone, a chatbot.")
    print("I can do the following:")
    print("1. Longest Word")
    print("2. Calculator")
    print("3. Math Quiz")
    print("4. Turtle Race")
    print("5. Shape Drawer")
    print("6. Coin Toss game")
    print("7. Exit")
    activity = input("What would you like to do today: ")
    return activity

def LongWord():
    print("The Longest Word in the English Language is pneumonoultramicroscopicsilicovolcanoconiosis.")
    print("It has 45 letters.")
    print("But there is an even longer word!")
    print("Titin is a protein. It's full chemical name has 189,819 letters!")
   
def addition():
    num1 = float(input("First Number: "))
    num2 = float(input("Second Number: "))
    result = num1 + num2
    print(f"{num1} + {num2} = {round(result, 2)}")
def subtraction():
    num1 = float(input("First Number: "))
    num2 = float(input("Second Number: "))
    result = num1 - num2
    print(f"{num1} - {num2} = {round(result, 2)}")              
def multiplication():
    num1 = float(input("First Number: "))
    num2 = float(input("Second Number: "))
    result = num1 * num2
    print(f"{num1} * {num2} = {round(result, 2)}")
def division():
    num1 = float(input("First Number: "))
    num2 = float(input("Second Number: "))
    if num2 == 0:
        print("Not defined")
    else:
        result = num1 / num2
        print(f"{num1} / {num2} = {round(result, 2)}")  
def Calculator():
    while True:
        print("CALCULATOR")
        print()
        print()
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")

        choice = int(input("Please enter your choice - "))

        if choice == 1:
            addition()
        elif choice == 2:
            subtraction()

        elif choice == 3:
            multiplication()

        elif choice == 4:
            division()

        elif choice == 5:
            print("Goodbye")
            break
        else:
            print("Invalid Choice")


    
def MathQuiz():
    print("This is a Math Quiz!")
    print("You have 5 questions to answer.")
    print("For each correct answer, you get 1 point.")
    print("At the end, your total score will be displayed.")
    print("Let's begin!")
    score = 0
    ans1 = input("Q1. What is the square root of 121?")
    if ans1 == "11":
        score = score + 1
        print("Correct!")
    else:
        print("Incorrect")
    ans2 = input("Q2. What is 12 * 12?")
    if ans2 == "144":
        score = score + 1
        print("Correct!")
    else:
        print("Incorrect")
    ans3 = input("Q3. What is 15 + 28?")
    if ans3 == "43":
        score = score + 1
        print("Correct!")
    else:
        print("Incorrect")
    ans4 = input("Q4. What is 100 squared?")
    if ans4 == "10000":
        score = score + 1
        print("Correct!")
    else:
        print("Incorrect")
    ans5 = input("Q5. What is 14 / 5?")
    if ans5 == "2.8":
        score = score + 1
        print("Correct!")
    else:
        print("Incorrect")

    print(f"Your final score is {score} out of 5.")

def RandomTurtlerace():
    speed(0)
    penup()
    goto(-140, 140)

    for i in range(15):
        write(i, align="center")
        right(90)
        for x in range(10):
            penup()
            forward(10)
            pendown()
            forward(10)
        penup()
        backward(200)
        left(90)
        forward(20)

    t1 = Turtle()
    t1.color("red")
    t1.shape("turtle")
    t1.penup()
    t1.goto(-160,100)
    t1.pendown()
    for turn in range(10):
        t1.right(36)


    t2 = Turtle()
    t2.color("black")
    t2.shape("turtle")
    t2.penup()
    t2.goto(-160,70)
    t2.pendown()
    for turn in range(72):
        t2.left(5)
        

    t3 = Turtle()
    t3.color("blue")
    t3.shape("turtle")
    t3.penup()
    t3.goto(-160,40)
    t3.pendown()
    for turn in range(36):
        t3.right(10)


    t4 = Turtle()
    t4.color("green")
    t4.shape("turtle")
    t4.penup()
    t4.goto(-160,10)
    t4.pendown()
    for turn in range(6):
        t4.left(60)


    t5 = Turtle()
    t5.color("orange")
    t5.shape("turtle")
    t5.penup()
    t5.goto(-160,-20)
    t5.pendown()
    for turn in range(2):
        t5.right(180)
        
        
    for turn in range(100):
        t1.forward(randint(1,5))
        t2.forward(randint(1,5))
        t3.forward(randint(1,5))
        t4.forward(randint(1,5))
        t5.forward(randint(1,5))

    mainloop()


def draw_shapes():
    print("I can draw any shape you want! Just give me the number of sides and I'll make a shape.")
    sides = int(input("Number Of Sides: "))
    angle = 360/sides
    length = int(input("How long should the side be: "))
    color = input("Which color do you want? ")


    fillcolor(color)
    begin_fill()
    for i in range(sides):
        forward(length)
        right(angle)
    end_fill()
    mainloop()


def coin_toss():
    
    games = int(input("How many games do you want to play? "))
    score = 0


    for i in range(games):
        side_choice = input("Which side do you choose - Heads or Tails. [1/2]? ")
        coin_side_num = randint(1,2)
        
        
        
        if coin_side_num == 1:
            coin_side = "Heads"
        else:
            coin_side = "Tails"
        

        if (side_choice.lower() == "heads") or (side_choice == "1") and coin_side == "Tails":
            print("Unlucky!")
            print("The coin tossed Tails.")
        elif (side_choice.lower() == "tails") or (side_choice == "2") and coin_side == "Heads":
            print("Unlucky!")
            print("The coin tossed Heads.")
        else:
            print("You Won!")
            print("The coin also tossed the same.")
            score = score + 1


    print(f"You won {score} out of {games} games!")



while True:
    activity = greet()
    if activity == "2":
        Calculator()
    elif activity == "1":
        LongWord()
    elif activity == "3":
        MathQuiz()
    elif activity == "4":
        RandomTurtlerace()
    elif activity == "5":
        draw_shapes()
    elif activity == "6":
        coin_toss()
    elif activity == "7":
        print("Goodbye")
        break
    else:
        print("Invalid Choice")
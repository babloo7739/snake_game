import turtle
import random
import time

# Game variables
delay = 0.1
sc = 0
hs = 0
bodies = []  # Snake body segments

# Set up the screen
s = turtle.Screen()
s.title("Snake Game")
s.bgcolor("light blue")
s.setup(width=600, height=600)
s.tracer(0)  # Turn off automatic screen updates

# Create snake head
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("blue")
head.fillcolor("red")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Create food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.fillcolor("blue")
food.penup()
food.goto(0, 100)

# Score display
sb = turtle.Turtle()
sb.speed(0)
sb.color("black")
sb.penup()
sb.hideturtle()
sb.goto(-250, 250)
sb.write("Score: 0 | Highest Score: 0", align="left", font=("Arial", 14, "normal"))

# Movement functions
def moveUp():
    if head.direction != "down":
        head.direction = "up"

def moveDown():
    if head.direction != "up":
        head.direction = "down"

def moveLeft():
    if head.direction != "right":
        head.direction = "left"

def moveRight():
    if head.direction != "left":
        head.direction = "right"

def moveStop():
    head.direction = "stop"

def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)
    elif head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)
    elif head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)
    elif head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)

# Keyboard bindings
s.listen()
s.onkeypress(moveUp, "Up")
s.onkeypress(moveDown, "Down")
s.onkeypress(moveLeft, "Left")
s.onkeypress(moveRight, "Right")
s.onkeypress(moveStop, "space")

# Main game loop
try:
    while True:
        s.update()
        
        # Check for collision with border
        if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 290 or head.ycor() < -290:
            time.sleep(1)
            head.goto(0, 0)
            head.direction = "stop"
            
            # Hide body segments
            for body in bodies:
                body.hideturtle()
            bodies.clear()
            
            # Reset score and delay
            sc = 0
            delay = 0.1
            sb.clear()
            sb.write("Score: {} | Highest Score: {}".format(sc, hs), align="left", font=("Arial", 14, "normal"))
        
        # Check for collision with food
        if head.distance(food) < 20:
            # Move food to random position
            x = random.randint(-290, 290)
            y = random.randint(-290, 290)
            food.goto(x, y)
            
            # Add new body segment
            new_segment = turtle.Turtle()
            new_segment.speed(0)
            new_segment.shape("square")
            new_segment.color("red")
            new_segment.penup()
            bodies.append(new_segment)
            
            # Increase score
            sc += 10
            if sc > hs:
                hs = sc
            
            # Increase speed
            delay -= 0.0001
            if delay < 0.01:  # Set a minimum delay
                delay = 0.01
                
            # Update score display
            sb.clear()
            sb.write("Score: {} | Highest Score: {}".format(sc, hs), align="left", font=("Arial", 14, "normal"))
        
        # Move body segments in reverse order
        for index in range(len(bodies)-1, 0, -1):
            x = bodies[index-1].xcor()
            y = bodies[index-1].ycor()
            bodies[index].goto(x, y)
        
        # Move first segment to head position
        if len(bodies) > 0:
            x = head.xcor()
            y = head.ycor()
            bodies[0].goto(x, y)
        
        move()
        
        # Check for head collision with body
        for segment in bodies:
            if segment.distance(head) < 20:
                time.sleep(1)
                head.goto(0, 0)
                head.direction = "stop"
                
                # Hide body segments
                for segment in bodies:
                    segment.hideturtle()
                bodies.clear()
                
                # Reset score and delay
                sc = 0
                delay = 0.1
                sb.clear()
                sb.write("Score: {} | Highest Score: {}".format(sc, hs), align="left", font=("Arial", 14, "normal"))
        
        time.sleep(delay)

except turtle.Terminator:
    # This exception occurs when the turtle window is closed
    print("Game closed")
except Exception as e:
    print(f"An error occurred: {e}")

from turtle import *

class Sprite(Turtle):
    def __init__(self, x, y, step, shape, color):
        super().__init__()
        self.penup()
        self.speed(0)
        self.goto(x, y)
        self.color(color)
        self.shape(shape)
        self.step = step
        #self.points = 0
    def move_up(self):
        self.goto(self.xcor(), self.ycor()+ self.step )    
    def move_down(self):
        self.goto(self.xcor(), self.ycor()- self.step ) 
    def move_right(self):
        self.goto(self.xcor() + self.step, self.ycor())    
    def move_left(self):
        self.goto(self.xcor() - self.step, self.ycor()) 

    def is_collide(self, sprite):
        dist = self.distance(sprite.xcor(), sprite.ycor())
        if dist < 30:
            return True
        else:
            return False

    def set_move(self, x_start, y_start, x_end, y_end):
        self.x_start = x_start
        self.y_start = y_start
        self.x_end = x_end
        self.y_end = y_end
        self.goto(x_start, y_start)
        self.setheading(self.towards(x_end, y_end))  # определяем направление движения
    
    def make_step(self):      
        self.forward(self.step)
        if self.distance(self.x_end, self.y_end) < self.step: 
            self.set_move(self.x_end, self.y_end, self.x_start, self.y_start)

    
player = Sprite(0, -100, 10, 'circle', 'orange')
enemy1 = Sprite(-200, 0, 20, 'square', 'red')
enemy1.set_move(-200, 0, 200,0)
enemy2 = Sprite(200, 70, 20, 'square', 'red')
enemy2.set_move(200, 70, -200, 70)
finish = Sprite(0, 120, 0, 'triangle', 'green')

scr = player.getscreen()
scr.listen()

scr.onkey(player.move_up, "Up")
scr.onkey(player.move_down, "Down")
scr.onkey(player.move_right, "Right")
scr.onkey(player.move_left, "Left")


total_score = 0
while total_score < 3:
    enemy1.make_step()
    enemy2.make_step()
    if player.is_collide(finish):
        total_score += 1
        player.goto(0, -100)
    if player.is_collide(enemy1) or player.is_collide(enemy2):
        finish.hideturtle()
        break
enemy1.hideturtle()
enemy2.hideturtle()

if total_score == 3:
    player.goto(0, 0)
    player.color('green')
    player.write('YOU win', font = ("Arial", 18, "bold"))
else:
    player.goto(0, 0)
    player.color('red')
    player.write('GAME OVER', font = ("Arial", 18, "bold"))



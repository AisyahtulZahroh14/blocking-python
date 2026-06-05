import turtle as tt
import colorsys as cs

# Mengatur kecepatan turtle
tt.speed( 10)
tt.setup(800,800)
tt.tracer(10)
tt.width(2)
tt.bgcolor("black")

for j in range (25) :
    for i in range (15) :
        tt.color(cs.hsv_to_rgb(15, j/25,1))
        tt.right(90)
        tt.circle(200-j*4,90)
        tt.left(90)
        tt.circle(200-j*4,90)
        tt.right(180)
        tt.circle(50,24)
tt.hideturtle()
tt.done()   
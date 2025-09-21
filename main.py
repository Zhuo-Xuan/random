#   a123_apple_1.py
import turtle as trtl
import random as rand

#-----setup-----
letters = ["A","S","D","F","G","H","J","K","L","Z","X","C","V","B","N","M","Q","W","E","R","T","Y","U","I","O","P"]
apple_list = []
apple_letters = []
letters_draw = []
for i in range (5):
  apple_list.append(trtl.Turtle())
  letters_draw.append(trtl.Turtle())
  current_choice = rand.choice(letters)
  while current_choice in apple_letters:
     current_choice = rand.choice(letters)
  apple_letters.append(current_choice)

apple_image = "apple.gif" # Store the file name of your shape
drawer = trtl.Turtle()
drawer.hideturtle()
letter = trtl.Turtle()
letter.hideturtle()
wn = trtl.Screen()
wn.setup(width=1.0, height=1.0)
wn.addshape(apple_image) # Make the screen aware of the new file
wn.bgpic("background.gif")

#-----functions-----
# given a turtle, set that turtle to be shaped by the image file
def draw_apple(index):
  apple_list[index].shape(apple_image)
  apple_list[index].penup()
  apple_list[index].setx(rand.randint(-220,220))
  apple_list[index].sety(rand.randint(0,150))
  wn.update()

def fall_apple(index):
    letters_draw[index].clear()
    apple_list[index].penup()
    apple_list[index].speed(1)
    apple_list[index].sety(-150)
    apple_list[index].hideturtle()

def show_letter(index):
    go_x = apple_list[index].xcor()
    go_y = apple_list[index].ycor()
    letters_draw[index].penup() 
    letters_draw[index].hideturtle()
    letters_draw[index].goto(go_x - 15, go_y - 35) 
    letters_draw[index].color("white")
    letters_draw[index].write(apple_letters[index], font=("Arial", 40, "bold"))     
# This function takes care of font and color.
def drawA():
  drawer.clear()
  drawer.color("blue")
  drawer.write("A", font=("Arial", 74, "bold")) 
  if "A" in apple_letters:
    index = apple_letters.index("A")
    fall_apple(index)
def drawS():
  drawer.clear()
  drawer.color("blue")
  drawer.write("S", font=("Arial", 74, "bold")) 
  if "S" in apple_letters:
    index = apple_letters.index("S")
    fall_apple(index)
def drawD():
  drawer.clear()
  drawer.color("blue")
  drawer.write("D", font=("Arial", 74, "bold")) 
  if "D" in apple_letters:
    index = apple_letters.index("D")
    fall_apple(index)
def drawF():
  drawer.clear()
  drawer.color("blue")
  drawer.write("F", font=("Arial", 74, "bold")) 
  if "F" in apple_letters:
    index = apple_letters.index("F")
    fall_apple(index)
def drawG():
  drawer.clear()
  drawer.color("blue")
  drawer.write("G", font=("Arial", 74, "bold")) 
  if "G" in apple_letters:
    index = apple_letters.index("G")
    fall_apple(index)
def drawH():
  drawer.clear()
  drawer.color("blue")
  drawer.write("H", font=("Arial", 74, "bold")) 
  if "H" in apple_letters:
    index = apple_letters.index("H")
    fall_apple(index)
def drawJ():
  drawer.clear()
  drawer.color("blue")
  drawer.write("J", font=("Arial", 74, "bold")) 
  if "J" in apple_letters:
    index = apple_letters.index("J")
    fall_apple(index)
def drawK():
  drawer.clear()
  drawer.color("blue")
  drawer.write("K", font=("Arial", 74, "bold")) 
  if "K" in apple_letters:
    index = apple_letters.index("K")
    fall_apple(index)
def drawL():
  drawer.clear()
  drawer.color("blue")
  drawer.write("L", font=("Arial", 74, "bold")) 
  if "L" in apple_letters:
    index = apple_letters.index("L")
    fall_apple(index)
def drawZ():
  drawer.clear()
  drawer.color("blue")
  drawer.write("Z", font=("Arial", 74, "bold")) 
  if "Z" in apple_letters:
    index = apple_letters.index("Z")
    fall_apple(index)
def drawX():
  drawer.clear()
  drawer.color("blue")
  drawer.write("X", font=("Arial", 74, "bold")) 
  if "X" in apple_letters:
    index = apple_letters.index("X")
    fall_apple(index)
def drawC():
  drawer.clear()
  drawer.color("blue")
  drawer.write("C", font=("Arial", 74, "bold")) 
  if "C" in apple_letters:
    index = apple_letters.index("C")
    fall_apple(index)
def drawV():
  drawer.clear()
  drawer.color("blue")
  drawer.write("V", font=("Arial", 74, "bold")) 
  if "L" in apple_letters:
    index = apple_letters.index("V")
    fall_apple(index)
def drawB():
  drawer.clear()
  drawer.color("blue")
  drawer.write("B", font=("Arial", 74, "bold")) 
  if "B" in apple_letters:
    index = apple_letters.index("B")
    fall_apple(index)
def drawN():
  drawer.clear()
  drawer.color("blue")
  drawer.write("N", font=("Arial", 74, "bold")) 
  if "N" in apple_letters:
    index = apple_letters.index("N")
    fall_apple(index)
def drawM():
  drawer.clear()
  drawer.color("blue")
  drawer.write("M", font=("Arial", 74, "bold")) 
  if "M" in apple_letters:
    index = apple_letters.index("M")
    fall_apple(index)
def drawQ():
  drawer.clear()
  drawer.color("blue")
  drawer.write("Q", font=("Arial", 74, "bold")) 
  if "Q" in apple_letters:
    index = apple_letters.index("Q")
    fall_apple(index)
def drawW():
  drawer.clear()
  drawer.color("blue")
  drawer.write("W", font=("Arial", 74, "bold")) 
  if "W" in apple_letters:
    index = apple_letters.index("W")
    fall_apple(index)
def drawE():
  drawer.clear()
  drawer.color("blue")
  drawer.write("E", font=("Arial", 74, "bold")) 
  if "E" in apple_letters:
    index = apple_letters.index("E")
    fall_apple(index)
def drawR():
  drawer.clear()
  drawer.color("blue")
  drawer.write("R", font=("Arial", 74, "bold")) 
  if "R" in apple_letters:
    index = apple_letters.index("R")
    fall_apple(index)
def drawT():
  drawer.clear()
  drawer.color("blue")
  drawer.write("T", font=("Arial", 74, "bold")) 
  if "T" in apple_letters:
    index = apple_letters.index("T")
    fall_apple(index)
def drawY():
  drawer.clear()
  drawer.color("blue")
  drawer.write("Y", font=("Arial", 74, "bold")) 
  if "Y" in apple_letters:
    index = apple_letters.index("Y")
    fall_apple(index)
def drawU():
  drawer.clear()
  drawer.color("blue")
  drawer.write("U", font=("Arial", 74, "bold")) 
  if "U" in apple_letters:
    index = apple_letters.index("U")
    fall_apple(index)
def drawI():
  drawer.clear()
  drawer.color("blue")
  drawer.write("I", font=("Arial", 74, "bold")) 
  if "I" in apple_letters:
    index = apple_letters.index("I")
    fall_apple(index)
def drawO():
  drawer.clear()
  drawer.color("blue")
  drawer.write("O", font=("Arial", 74, "bold")) 
  if "O" in apple_letters:
    index = apple_letters.index("O")
    fall_apple(index)
def drawP():
  drawer.clear()
  drawer.color("blue")
  drawer.write("P", font=("Arial", 74, "bold")) 
  if "P" in apple_letters:
    index = apple_letters.index("P")
    fall_apple(index)
  
#-----function calls-----
for i in range(5):
   draw_apple(i)
   show_letter(i)

# This call to the onkeypress function sets draw_an_A as the function
# that will be called when the "a" key is pressed.
wn.onkeypress(drawA,"a")
wn.onkeypress(drawS,"s")
wn.onkeypress(drawD,"d")
wn.onkeypress(drawF,"f")
wn.onkeypress(drawG,"g")
wn.onkeypress(drawH,"h")
wn.onkeypress(drawJ,"j")
wn.onkeypress(drawK,"k")
wn.onkeypress(drawL,"l")
wn.onkeypress(drawZ,"z")
wn.onkeypress(drawX,"x")
wn.onkeypress(drawC,"c")
wn.onkeypress(drawV,"v")
wn.onkeypress(drawB,"b")
wn.onkeypress(drawN,"n")
wn.onkeypress(drawM,"m")
wn.onkeypress(drawQ,"q")
wn.onkeypress(drawW,"w")
wn.onkeypress(drawE,"e")
wn.onkeypress(drawR,"r")
wn.onkeypress(drawT,"t")
wn.onkeypress(drawY,"y")
wn.onkeypress(drawU,"u")
wn.onkeypress(drawI,"i")
wn.onkeypress(drawO,"o")
wn.onkeypress(drawP,"p")
wn.listen()

wn.mainloop()
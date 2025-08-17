from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import math


raindrop_cord_and_lengths = []
for i in range(250):
    x = random.randint(0,1200)
    y = random.randint(650,700)
    speed = random.uniform(1,3)
    raindrop_cord_and_lengths.append([x,700,x,y,speed])

r,g,b = 0.0, 0.0, 0.0
rain_color_green, rain_color_alpha= 0.0, 0.0
house_color_green = 0.1

def showScreen():
    global raindrop_cord_and_lengths,r,g,b,rain_color_green,house_color_green
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    iterate()
    glEnable(GL_SCISSOR_TEST)
    glScissor(0, 0, 1200, 400)  
    glClearColor(0.0, 1.0, 0.0, 0.0) 
    glClear(GL_COLOR_BUFFER_BIT)
    glScissor(0, 400, 1200, 300)  
    glClearColor(r, g, b, 0.0) 
    glClear(GL_COLOR_BUFFER_BIT)
    glDisable(GL_SCISSOR_TEST) 
    #Drawing the house
    glColor3f(0.4, house_color_green, 0.0)
    x1,x2 = 450,720
    for i in range(300,470):
        draw_lines(x1,i,x2,i)
    #Door
    glColor4f(1.0, 0.5, 0.0, 0.0)
    x1,x2 = 570,600
    for i in range(300,360):
        draw_lines(x1,i,x2,i)
    glColor3f(0.1, 0.0, 0.0)
    draw_lines(580,330,590,330)
    draw_lines(580,340,590,340)
    draw_lines(580,330,580,340)
    draw_lines(590,330,590,340)
    draw_lines(585,330,585,340)
    draw_lines(580,335,590,335)
    draw_points(590,325)
    #Windows
    glColor3f(0.0, 0.7, 0.9)
    x1,x2 = 500,540
    for i in range(360,400):
        draw_lines(x1,i,x2,i)
    x1,x2 = 630,670
    for i in range(360,400):
        draw_lines(x1,i,x2,i)
    glColor3f(0.0,0.0,1.0)
    draw_lines(520,400,520,360)
    draw_lines(500,380,540,380)
    draw_lines(630,380,670,380)
    draw_lines(650,400,650,360)
    #Roof
    glColor4f(1.0, 0.5, 0.0, 0.0)
    draw_triangles(450,470,720,470,585,560)
    #Rain
    glColor4f(0.0, rain_color_green, 1.0, rain_color_alpha)
    for i in raindrop_cord_and_lengths:
        x1,y1,x2,y2 = i[:4]
        draw_lines(x1, y1, x2, y2)
    glutSwapBuffers()

def draw_points(x, y):
    glPointSize(2) 
    glBegin(GL_POINTS)
    glVertex2f(x,y) 
    glEnd()

def draw_lines(x,y,x1,x2):
    glLineWidth(2)
    glBegin(GL_LINES)
    glVertex2f(x,y)
    glVertex2f(x1,x2)
    glEnd()

def draw_triangles(a,b,c,d,e,f):
    glBegin(GL_TRIANGLES)
    glVertex2f(a,b)
    glVertex2f(c,d)
    glVertex2f(e,f)
    glEnd()

def iterate():
    glViewport(0, 0, 1200, 700)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0.0, 1200, 0.0, 700, 0.0, 1.0)
    glMatrixMode (GL_MODELVIEW)
    glLoadIdentity()

def update():
    global raindrop_cord_and_lengths,speed
    for i in raindrop_cord_and_lengths:
        if i[0]==i[2]:    
            i[1]-=i[4]
            i[3]-=i[4]
        elif i[2]>i[0]:
            i[1]-=i[4]
            i[3]-=i[4]
            i[0]+=i[4]
            i[2]+=i[4]
        else:
            i[1]-=i[4]
            i[3]-=i[4]
            i[0]-=i[4]
            i[2]-=i[4]
        if i[1]<=0 or i[2]>=1200 or i[2]<=0:
            x = random.randint(0,1200)
            i[0] = x
            i[1]=700
            i[2] = x
            i[3]=random.randint(650,700)
    glutPostRedisplay()

def specialkeylistener(key, x, y):
    global raindrop_cord_and_lengths,global_theta
    if key==GLUT_KEY_RIGHT:
        theta=-10
        for i in raindrop_cord_and_lengths:
            translated_b_x_coordinate = i[2] - i[0]
            translated_b_y_coordinate = i[3] - i[1] 
            b_rotated_x_coordinate = translated_b_x_coordinate*math.cos(theta)-translated_b_y_coordinate*math.sin(theta)
            b_rotated_y_coordinate = translated_b_x_coordinate*math.sin(theta)-translated_b_y_coordinate*math.cos(theta) 
            i[2]=b_rotated_x_coordinate+i[0]
            i[3]=b_rotated_y_coordinate+i[1]

    if key==GLUT_KEY_LEFT:
        theta=10
        for i in raindrop_cord_and_lengths:
            translated_b_x_coordinate = i[2] - i[0]
            translated_b_y_coordinate = i[3] - i[1] 
            b_rotated_x_coordinate = translated_b_x_coordinate*math.cos(theta)-translated_b_y_coordinate*math.sin(theta)
            b_rotated_y_coordinate = translated_b_x_coordinate*math.sin(theta)-translated_b_y_coordinate*math.cos(theta) 
            i[2]=b_rotated_x_coordinate+i[0]
            i[3]=b_rotated_y_coordinate+i[1]
    glutPostRedisplay()

def keyboardListener(key, x, y):
    global r,g,b,rain_color_alpha,rain_color_green,house_color_green
    if key==b'w' and r<1.0:
        r+=0.1
        g+=0.1
        b+=0.1
        rain_color_green+=0.1
        rain_color_alpha+=0.1
        if house_color_green<0.3:
            house_color_green+=0.1

    if key==b's' and r>0.0:
        r-=0.1
        g-=0.1
        b-=0.1
        rain_color_green-=0.1
        rain_color_alpha-=0.1
        if house_color_green>0.1:
            house_color_green-=0.1
    glutPostRedisplay()

glutInit()
glutInitDisplayMode(GLUT_RGBA)
glutInitWindowSize(1200, 700) #window size
glutInitWindowPosition(0, 0)
wind = glutCreateWindow(b"Rain House") #window name
glutDisplayFunc(showScreen)
glutIdleFunc(update)
glutSpecialFunc(specialkeylistener)
glutKeyboardFunc(keyboardListener)
glutMainLoop()
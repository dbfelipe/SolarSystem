# COSC 4370 - Homework 2 
# Daniel Felipe - 2006112

import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import math

# Setup
pygame.init()
screen = pygame.display.set_mode((800, 600), DOUBLEBUF | OPENGL)
pygame.display.set_caption("Solar System HW2")

gluPerspective(45, 800 / 600, 1, 100.0)
glEnable(GL_DEPTH_TEST)
glTranslatef(0.0, -0.0, -35.0)  


orbit_angle = 0

# Planet data
planets = [
    {"name": "Mercury", "size": 0.38, "distance": 5, "color": (1, 0, 0), "period": 87.97},
    {"name": "Venus",   "size": 0.95, "distance": 7.5, "color": (0, 1, 0), "period": 224.7},
    {"name": "Earth",   "size": 1.00, "distance": 10, "color": (0, 0, 1), "period": 365.26},
    {"name": "Mars",    "size": 0.53, "distance": 13, "color": (1, 0, 0), "period": 686.98},
]
moon = {"size": 0.27, "distance": 1.5, "color": (0.7, 0.7, 0.7), "period": 27.3}

def draw_sphere(radius, color):
    glColor3fv(color)
    quad = gluNewQuadric()
    gluQuadricNormals(quad, GLU_SMOOTH)
    gluSphere(quad, radius, 20, 20)

def draw_orbit(radius):
    glColor3f(0.5, 0.5, 0.5)
    glBegin(GL_LINE_LOOP)
    for i in range(100):
        angle = 2 * math.pi * i / 100
        x = radius * math.cos(angle)
        y = radius * math.sin(angle)
        glVertex3f(x, y, 0)
    glEnd()

def draw_axes():
    glBegin(GL_LINES)
    glColor3f(1, 0, 0)
    glVertex3f(0, 0, 0)
    glVertex3f(3, 0, 0)
    glColor3f(0, 1, 0)
    glVertex3f(0, 0, 0)
    glVertex3f(0, 3, 0)
    glColor3f(0, 0, 1)
    glVertex3f(0, 0, 0)
    glVertex3f(0, 0, 3)
    glEnd()

clock = pygame.time.Clock()
running = True

while running:
    dt = clock.tick(60)
    orbit_angle += 1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    # Draw Sun
    glPushMatrix()
    draw_axes()
    draw_sphere(2.0, (1, 1, 0))
    glPopMatrix()

    # Orbit rings
    for p in planets:
        draw_orbit(p["distance"])

    # Planets and Moon
    for p in planets:
        glPushMatrix()
        angle = orbit_angle * (365.26 / p["period"])
        x = p["distance"] * math.cos(math.radians(angle))
        y = p["distance"] * math.sin(math.radians(angle))
        glTranslatef(x, y, 0)
        draw_sphere(p["size"], p["color"])

        if p["name"] == "Earth":
            glPushMatrix()
            moon_angle = orbit_angle * (365.26 / moon["period"])
            mx = moon["distance"] * math.cos(math.radians(moon_angle))
            my = moon["distance"] * math.sin(math.radians(moon_angle))
            glTranslatef(mx, my, 0)
            draw_sphere(moon["size"], moon["color"])
            glPopMatrix()

        glPopMatrix()

    pygame.display.flip()

pygame.quit()


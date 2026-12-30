import pygame
import random
import time 

pygame.init()

black = (0, 0, 0)
blue = (0, 0, 255)
red = (255, 0, 0)
dark_red = (130, 0, 0)
green = (0, 255, 0)

width = 600
height = 400

dis = pygame.display.set_mode((width, height))
pygame.display.set_caption("Totally normal snake game XD")

clock = pygame.time.clock()


snake_block = 10
base_speed = 15
font_style = pygame.font.SysFont("courier", 20, bold=True)

snake_block = 10
base_speed = 15

font_style = pygame.font.SysFont("courier", 20, bold=True)
score_font = pygame.font.SysFont("courier", 20)

def our_snake(snake_block, snake_list):
    for x in snake_list:
        pygame.draw.rect(dis, blue, [x[0], x[1], snake_block, snake_block])


def message(msg, color, y_displace=0, font=font_style):
    mesg = font.render(msg, True, color)

    x_pos = width / 2 - mesg.get_rect().width / 2
    y_pos = height / 2 + y_displace

    dis.blit(mesg, [x_pos, y_pos])
    


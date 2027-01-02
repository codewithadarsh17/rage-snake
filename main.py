import pygame
import random
import time 

pygame.init()
pygame.mixer.init()
pygame.mixer.music.load("bg_music.mp3")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)     

black = (0, 0, 0)
blue = (0, 0, 255)
red = (255, 0, 0)
dark_red = (130, 0, 0)
green = (0, 255, 0)

width = 600
height = 400

dis = pygame.display.set_mode((width, height))
pygame.display.set_caption("Totally normal snake game XD")

clock = pygame.time.Clock()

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

    #looops

def game_intro():
    intro = True
    title_font = pygame.font.SysFont("courier", 36, bold=True)
    btn_font = pygame.font.SysFont("courier", 19, bold=True)
    small_font = pygame.font.SysFont("courier", 15)


    while intro:
        dis.fill(black)
        pygame.draw.rect(dis, green, [20, 20, width - 40, height - 40], 3)

        title = title_font.render("SNAKE GAME", True, green)
        dis.blit(title, title.get_rect(center=(width / 2, 90)))
        sub = small_font.render("absoluterly normal snake game (no bugs trust me)", True, (220, 220, 220))
        dis.blit(sub, sub.get_rect(center=(width / 2, 128)))

        for bx in [220, 240, 260, 280]:
            pygame.draw.rect(dis, (50, 153, 213), [bx, 175, 18, 18])
        pygame.draw.rect(dis, black, [292, 179, 3, 3])
        pygame.draw.rect(dis, black, [292, 187, 3, 3])
        pygame.draw.rect(dis, red, [360, 175, 18, 18])

        pygame.draw.rect(dis, green, [190, 235,220, 45], 2)
        play_txt = btn_font.render("PRESS C TO PLAY", True, green)
        dis.blit(play_txt, play_txt.get_rect(center=(width / 2, 257)))   #diplay surface

        quit_txt = small_font.render ("PRESS Q TO QUIT", True, (170, 170, 170))
        dis.blit(quit_txt, quit_txt.get_rect(center=(width / 2, 300)))

        ctrl_txt = small_font.render("USE ARROW KEYS TO MOVE", True, (120, 120, 120))
        dis.blit(ctrl_txt, ctrl_txt.get_rect(center=(width / 2, 330)))


        pygame.display.update()
        clock.tick(15)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.quit()
                    quit()
                if event.key == pygame.K_c:
                    intro = False
                                     
def gameLoop():
    game_over = False
    game_close = False
    x1 = width / 2
    y1 = height / 2
    x1_change = 0
    y1_change = 0
    snake_List = []
    Length_of_snake = 1
    score = 0
    current_speed = base_speed

    trap_active = False
    trapx = -100
    trapy = -100

    def spawn_food(max_size):
        return round(random.randrange(0, max_size - snake_block) / 10.0) * 10.0
    
    foodx = spawn_food(width)
    foody = spawn_food(height)
    over_font = pygame.font.SysFont("courier", 34, bold=True)
    btn_font = pygame.font.SysFont("courier", 17, bold=True)
    small_font = pygame.font.SysFont("courier", 15)

    while not game_over:
        while game_close == True:
            dis.fill(black)

            pygame.draw.rect(dis, red, [20, 20, width - 40, height - 40], 3)

            title = over_font.render("YOU GOT TROLLED!", True, red)
            dis.blit(title, title.get_rect(center=(width / 2, 85)))

            score_txt = font_style.render("SCORE: " + str(score), True, (220, 220, 220))
            dis.blit(score_txt, score_txt.get_rect(center=(width / 2, 132)))

            joke1 = small_font.render("might be skill issue or broken code?", True, (255, 220, 80))
            dis.blit(joke1, joke1.get_rect(center=(width / 2, 180)))

            joke2 = small_font.render("i'll never tell :)", True, (255, 220, 80))
            dis.blit(joke2, joke2.get_rect(center=(width / 2, 202)))

            pygame.draw.rect(dis, green, [150, 245, 300, 45], 2)
            again_txt = btn_font.render("PRESS C TO PLAY AGAIN", True, green)
            dis.blit(again_txt, again_txt.get_rect(center=(width / 2, 267)))

            quit_txt = small_font.render("PRESS Q TO QUIT", True, (170, 170, 170))
            dis.blit(quit_txt, quit_txt.get_rect(center=(width / 2, 324)))

            pygame.display.update()
            clock.tick(15)

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        gameLoop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x1_change = -snake_block
                    y1_change = 0
                elif event.key == pygame.K_RIGHT:
                    x1_change = snake_block
                    y1_change = 0
                elif event.key == pygame.K_UP:
                    y1_change = -snake_block
                    x1_change = 0
                elif event.key == pygame.K_DOWN:
                    y1_change = snake_block
                    x1_change = 0

        if x1 >= width or x1 < 0 or y1 >= height or y1 < 0:
            game_close = True
        x1 += x1_change
        y1 += y1_change
        if score >= 20:
            if abs(x1 - foodx) < 30 and abs(y1 - foody) < 30:
                if random.randint(1, 5) == 1:
                    foodx = spawn_food(width)
                    foody = spawn_food(height)
                    print("apple ran away lol")

        dis.fill(black)

        pygame.draw.rect(dis, red, [foodx, foody, snake_block, snake_block])
        
        pygame.draw.rect(dis, red, [trapx, trapy, snake_block, snake_block])

        snake_Head = []
        snake_Head.append(x1)
        snake_Head.append(y1)
        snake_List.append(snake_Head)

        if len(snake_List) > Length_of_snake:
            del snake_List[0]

        for x in snake_List[:-1]:
            if x == snake_Head:
                game_close = True
        our_snake(snake_block, snake_List)

        pygame.display.update()
        if x1 == foodx and y1 == foody:
            foodx = spawn_food(width)
            foody = spawn_food(height)

            foodx = spawn_food(width)
            foody = spawn_food(height)

        
            

            Length_of_snake += 1
            score += 10

            print("Grabbed food!!! Score is now:", score)
        elif x1 == trapx and y1 == trapy:
            game_close = True
        clock.tick(current_speed)

        

    pygame.quit()
    quit()

game_intro()
gameLoop()



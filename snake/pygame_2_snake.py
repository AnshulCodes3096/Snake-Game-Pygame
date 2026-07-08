import pygame
import random
import os
pygame.mixer.init()
game_bg=pygame.image.load('game_background.png')
pygame.init()
screenwidth=1200
screenheight=600
GameWin=pygame.display.set_mode((screenwidth,screenheight))
game_bg=pygame.transform.scale(game_bg,(screenwidth,screenheight)).convert_alpha()
game_end=pygame.image.load('end_game.png')
game_end=pygame.transform.scale(game_end,(screenwidth,screenheight)).convert_alpha()
eat_sound=pygame.mixer.Sound('eating.mp3')
white="#FFFFFF"
red="#FF0000"
cyan="#00FFFF"
black="#000000"
green="#3DD31C"

pygame.display.set_caption("Snake")
pygame.display.update()
clock=pygame.time.Clock()
font=pygame.font.SysFont(None,55)

def screenscore(text,color,x,y):
    screen_text=font.render(text,True,color)
    GameWin.blit(screen_text,(x,y))

def plot_snake(GameWin,color,snake_list,snake_size):
    for x,y in snake_list:
        #pygame.draw.circle(surface, color, center, radius, width=0)
        pygame.draw.circle(GameWin,color,[x,y],snake_size/2)
fps =60
def welcome():
    exit_game=False
    while not exit_game:
        background = pygame.image.load("background.png").convert_alpha()
        background = pygame.transform.scale(background, (screenwidth, screenheight))
        GameWin.blit(background, (0, 0))
        for event in pygame.event.get():
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_RETURN:
                    exit_game=True
            if event.type==pygame.QUIT:
                exit_game=True
                exit()
        pygame.display.update()
        clock.tick(fps)


def gameloop():
    pygame.mixer.music.load('bgm.mp3')
    pygame.mixer.music.play(-1)
    if(not os.path.exists("highscore.txt")):
        with open("highscore.txt","w") as f:
            f.write("0")
    with open("highscore.txt","r") as f:
        highscore= f.read()

    snake_list=[]
    snake_length=1
    exit_snake=False
    game_over=False
    snake_x=40
    snake_y=50
    snake_size=10
    velocity_x=0
    velocity_y=0
    init_velocity=2
    food_x=random.randint(5,screenwidth-50)
    food_y=random.randint(5,screenheight-50)
    score=0
    while not exit_snake:
        if game_over:

            with open("highscore.txt","w") as f:
                f.write(str(highscore))
            # GameWin.fill(white)
            GameWin.blit(game_end,(0,0))
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    exit_snake=True
                if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_RETURN:

                        gameloop()
        else:
            for event in pygame.event.get():
                # print(event)
                if event.type==pygame.QUIT:
                    exit_snake=True
                if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_RIGHT or event.key==pygame.K_d:
                        velocity_x=init_velocity
                        velocity_y=0
                    if event.key==pygame.K_DOWN or event.key==pygame.K_s:
                        velocity_y=init_velocity
                        velocity_x=0
                    if event.key==pygame.K_LEFT or event.key==pygame.K_a:
                        velocity_x=-init_velocity
                        velocity_y=0
                    if event.key==pygame.K_UP or event.key==pygame.K_w:
                        velocity_y=-init_velocity
                        velocity_x=0
                    if event.key==pygame.K_z:
                        score+=20
            snake_x+=velocity_x
            snake_y+=velocity_y
    
            # GameWin.fill(white)
            GameWin.blit(game_bg,(0,0))
    
            # pygame.draw.circle(surface, color, center, radius, width=0)
            if (score/10)%5==0 and score!=0:
                pygame.draw.circle(GameWin,green,[food_x,food_y],snake_size)  
                if abs(snake_x-food_x)<7 and abs(snake_y-food_y)<7:
                    
                    eat_sound.play()
                    score+=20
                    food_x=random.randint(5,screenwidth-50)
                    food_y=random.randint(5,screenheight-50)
                    snake_length+=10
                    # init_velocity+=0.05
                    if score>int(highscore):
                        highscore=score
            else:
                # pygame.draw.polygon(GameWin,red,[(food_x,food_y-snake_size), (food_x-snake_size,food_y+snake_size), (food_x+snake_size,food_y )],1)
                pygame.draw.circle(GameWin,red,[food_x,food_y],snake_size/2+2)  
                if abs(snake_x-food_x)<7 and abs(snake_y-food_y)<7:
                    eat_sound.play()
                    score+=10
                    food_x=random.randint(5,screenwidth-50)
                    food_y=random.randint(5,screenheight-50)
                    snake_length+=5
                    # init_velocity+=0.05
                    if score>int(highscore):
                        highscore=score
            screenscore("Score: "+str(score)+"   highscore: "+ str(highscore),cyan,1,1)
            head=[]
            head.append(snake_x)
            head.append(snake_y)
            snake_list.append(head)
            if len(snake_list)>snake_length:
                del snake_list[0]

            if head in snake_list[:-1]:
                pygame.mixer.music.load('death.mp3')
                pygame.mixer.music.play()
                GameWin.blit(game_end,(0,0))
                game_over=True
            if snake_x<0 or snake_x>screenwidth or snake_y<0 or snake_y>screenheight:
                pygame.mixer.music.load('death.mp3')
                pygame.mixer.music.play()
                GameWin.blit(game_end,(0,0))
                game_over=True
            plot_snake(GameWin,black,snake_list,snake_size)
        pygame.display.update()
        clock.tick(fps)

    pygame.quit()
    quit()
welcome()
gameloop()

"""pygame.draw.line(surface, color, start_pos, end_pos, width=1)

pygame.draw.rect(surface, color, rect, width=0)

pygame.draw.circle(surface, color, center, radius, width=0)

pygame.draw.ellipse(surface, color, rect, width=0)

pygame.draw.polygon(surface, color, points, width=0)   # Triangle, pentagon, etc.

pygame.draw.arc(surface, color, rect, start_angle, stop_angle, width=1)"""
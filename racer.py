import pygame, random, sys
pygame.init()

w,h = 500,700
screen = pygame.display.set_mode((w,h))
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial",25)

road_x = 80
road_w = 340

white=(255,255,255)
black=(0,0,0)
green=(0,130,0)
gray=(70,70,70)
red=(180,30,30)
blue=(30,120,220)
yellow=(255,200,0)

def reset():
    global player, obstcls, coins, speed, coincount, pause, gameover , level

    player = pygame.Rect(w//2-20,h-100,40,70)

    obstcls=[]
    for i in range(3):
        obstcls.append(pygame.Rect(random.randint(road_x+10,road_x+road_w-50),
                                   random.randint(-600,-100),40,70))

    coins = []
    speed = 6
    coincount = 0
    pause = False
    gameover = False
    level = 1

reset()

while True:
    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            pygame.quit(); sys.exit()

        if e.type==pygame.KEYDOWN:
            if e.key==pygame.K_ESCAPE:
                pygame.quit(); sys.exit()

            if e.key==pygame.K_r:
                reset()

            if e.key==pygame.K_p and not gameover:
                pause = not pause

    if not pause and not gameover:
        keys=pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.left>road_x:
            player.x-=8
        if keys[pygame.K_RIGHT] and player.right<road_x+road_w:
            player.x+=8

        # coins (weight)
        if random.randint(1,80)==1:
            weight=random.choice([1,2,3])
            c=pygame.Rect(random.randint(road_x+10,road_x+road_w-30),-20,20,20)
            coins.append((c,weight))

        # obstacles
        cur_speed = speed
        if player.x < road_x + 60 or player.x > road_x + road_w - 100:
            cur_speed = speed + 1
        for ob in obstcls:
            ob.y+=cur_speed
            if ob.top>h:
                ob.y=random.randint(-300,-100)
                ob.x=random.randint(road_x+10,road_x+road_w-50)

            if player.colliderect(ob):
                gameover=True

        # coins move
        for c in coins[:]:
            rect,weight=c
            rect.y+=cur_speed

            if rect.top>h:
                coins.remove(c)
            elif player.colliderect(rect):
                coincount+=weight
                coins.remove(c)

        # speed up
        if coincount >=50:
            speed=7.2
            level = 2
        if coincount >=100: 
            speed=9.5
            level = 3
        if coincount >= 150:
            speed = 13
            level = 3


    # draw
    screen.fill(green)
    pygame.draw.rect(screen,gray,(road_x,0,road_w,h))

    pygame.draw.rect(screen,blue,player)

    for ob in obstcls:
        pygame.draw.rect(screen,red,ob)

    for c in coins:
        rect,weight=c
        pygame.draw.ellipse(screen,yellow,rect)
        t=font.render(str(weight),True,black)
        screen.blit(t,(rect.x,rect.y))

    txt=font.render("score:"+str(coincount),True,white)
    screen.blit(txt,(10,10))
    lvl_text = font.render("level: " + str(level), True, white)
    screen.blit(lvl_text, (10, 40))

    if pause:
        screen.blit(font.render("pause",True,white),(200,300))

    if gameover:
        screen.blit(font.render("GAME OVER",True,white),(180,300))
        screen.blit(font.render("R - restart",True,white),(180,340))

    pygame.display.update()
    clock.tick(60)
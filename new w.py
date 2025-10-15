#pingpong video game or sth


import pygame     
import sys

pygame.init()     
screen=pygame.display.set_mode((500,500))  


ballpic=pygame.image.load("record.png")  
ballX=210
ballXchange=-0.2      
ballY=450
ballYchange=-0.05


boardpic=pygame.image.load("final.png")
boardX=210
boardY=470
boardXchange=0


def game_over_text(x,y):
    font_over=pygame.font.Font("freesansbold.ttf",50) 
    game_over=font_over.render("GAME OVER", True, (255,255,255))
    screen.blit(game_over,(x,y))


font_score=pygame.font.Font("freesansbold.ttf",20)  #THIS OPERATION TAKES LOTS OF COMPUTRE POWER so if u insert show_score_text method in the main loop, it will make game sooo much slower. so u gotta only need to download font once, not for every kadri. 
#that is why we locate it above the main method so that when we call the method in the main loop, it won't slow the game down. 

score=0
def show_score_text(x,y):
    show_score=font_score.render("score: "+str(score), True, (255,255,255))    #so render only takes three arguments and the first one should be a string so if we wanna insert actual score as well we gotta turn score into str and attach to score:
    screen.blit(show_score, (x,y))


game_over=False
running=True    
while running and not game_over:  

    for event in pygame.event.get():    
        if event.type == pygame.QUIT:   
            running=False               

        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_a:
                boardXchange-=0.4
            elif event.key==pygame.K_d:
                boardXchange=0.4

        if event.type==pygame.KEYUP:     #rom avushvebt am or gilaks cvlileba unda shewkdes X is
            if event.key==pygame.K_a or event.key==pygame.K_d:
                boardXchange=0


    boardX+=boardXchange    #es statement sachiroa rom anu davakavshirot boardX boardXchange-tan

    if boardX>415:      #800 imitom ara rom picari marcxnidan midis da magis sigrdzec unda chatvalo 
        boardX=415
    if boardX<0:
        boardX=0
            

    screen.fill((0,0,0))
    show_score_text(0,0)


    if ballX<=0:
        ballXchange=0.2
    if ballX>475:
        ballXchange=-0.2
    
    if ballY<=0:
        ballYchange=0.05
    if ballY>=453:
        ballYchange=-0.05
        
 
    
    ballX+=ballXchange
    ballY+=ballYchange
    

    if int(ballY)+17==boardY:
        print("pasuxebiA:", int(ballY)+17, boardY)
        print("hello") 
        if int(ballX) not in range(int(boardX)-100, int(boardX)+100):   #here was the main issue. ballX was a float and when u write range condition for a float, it does not work if the numbers inside range are ints. if 0.9 in range (0,2): print("okei") does not print okei because that is not how floats work. 
            print("game over")
            print(ballX)
            game_over=True    
            break 
        else:
            score+=1
            print("raio", score)

  

    screen.blit(ballpic,(ballX,ballY))
    screen.blit(boardpic,(boardX,boardY))
    pygame.display.update()                         


while game_over:
    game_over_text(100,230)
    pygame.display.update() 

    for event in pygame.event.get():    
        if event.type == pygame.QUIT:   
            game_over=False 

pygame.quit()
sys.exit()








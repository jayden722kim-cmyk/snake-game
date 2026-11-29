import pygame # Library 의사용
import sys                           # Steps : Handle event, main logic, drawing
import random

COLS = 30 # 가로 셀 개수                 # Cell vs Pixel
ROWS = 20 # 세로 셀 개수.              
CELL_SIZE = 16 # 셀 가로, 세로 크기

pygame.init() # pygame 프로그램에선 반드시 먼저 시랭해줘야 하는 코드

screen = pygame.display.set_mode((COLS * CELL_SIZE, ROWS * CELL_SIZE))
pygame.display.set_caption("도윤이 미니게임")
clock = pygame.time.Clock() # while 루프의 실랭 속도를 조절하는 객채

# load image
ground_image = pygame.image.load("snake-tutorial-assets/cells/ground.png").convert_alpha()
ground_image =pygame.transform.scale(ground_image, (16,16))

BLACK = (0, 0, 0) # (R,G,B)
LAVENDER = (220, 208, 255)
RED = (255,0,0)
GREEN = (0,225,0)
BLUE = (0,0,225)
PURPLE = (128,0,128)

font = pygame.font.SysFont(None, 40) # (글꼴 종류, 끌시 사이즈)

apple = (random.randint(0, COLS - 1), random.randint(0, ROWS - 1)) # -> (9, 6) 사과 랜덤 좌표
snake = [(3,11), (3,10), (3,9), (3,8), (2,8), (1,8), (1,9), (1,10)] # 1. Head 2. Tail  # snake = list and tuple(좌표)
dir = (1,0)
running = True
score = 0
while True:
    # 1. Handle event
    for event in pygame.event.get(): # 발생한 모든 event 가져와서 for 문 돌기    # event: 키보드누를때
        if event.type == pygame.QUIT: # pygame.QUIT : 게임종료 event
            running = False
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:      
            if event.key == pygame.K_DOWN:
                dir = (0,1)
            elif event.key == pygame.K_UP:
                dir = (0,-1)
            elif event.key == pygame.K_RIGHT:
                dir = (1,0)
            elif event.key == pygame.K_LEFT:
                dir = (-1,0)
    
    # 2. main logic
    head = snake[0]
    head_x = head[0]   
    head_y = head[1]
    dir_x = dir[0]
    dir_y = dir[1]
    new_head = (head_x + dir_x, head_y + dir_y)       # new_head = snake[0] -> True

    snake.insert(0, new_head) # Add the new head
    
    if snake[0] == apple:
       apple = (random.randint(0, COLS - 1), random.randint(0, ROWS - 1))
       score += 10 
    else:
        snake.pop() # Remove the Tail
        
    if new_head[0] < 0 or new_head[0] >= COLS or new_head[1]< 0 or new_head[1] >= ROWS : # snake 가 벽에부디치면 죽는다 
        pygame.quit()
        sys.exit()
                                             # slicing = [start:end:step]                       
    if new_head in snake[1::]:  #[1::]-> 맨앞자리를뺄려고 slicing 을서야됀다, new head 재왜 -> replaced  

        pygame.quit()          # snake 가 내몸에부디치면 죽는다     # new_head = snake[0] -> True
        sys.exit()    
    
    

    # 3. draw screen
    screen.fill((90, 90, 90))
    
    for i in range(ROWS) :
        for j in range(COLS) :
            rect = ground_image.get_rect(topleft = (j * CELL_SIZE, i * CELL_SIZE))
            screen.blit(ground_image, rect)
    
    for x, y in snake :
        pygame.draw.rect(screen, PURPLE, (x * CELL_SIZE , y * CELL_SIZE, CELL_SIZE, CELL_SIZE)) #(x 좌표,y 좌표, 가로길이, 세로길이)  
       
    pygame.draw.rect(screen, RED, (apple[0] * CELL_SIZE, apple[1] * CELL_SIZE, CELL_SIZE,CELL_SIZE)) # 사과그릴때
    
     
    text = font.render(f"score : {int(score)}", True, RED)
    text_rect = text.get_rect(topleft = (460,4)) #
    screen.blit(text,text_rect)
    
    score += 0.2
           
    pygame.display.update() # 화면을 전환
    
    clock.tick(5) # 속도 제어 -> 1초에 몆번 while 루프 시랭할건지 결정
    
    
            
        
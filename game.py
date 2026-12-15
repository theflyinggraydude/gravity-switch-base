import pygame 
pygame.init()
velocity_y = 0
gravity = 0.5
x=400
y=400
on_ground = False
grav_dir=1
window = pygame.display.set_mode((800, 800))
running=True
while running:
    pygame.time.delay(10)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and on_ground:
                velocity_y = -10 * grav_dir
                on_ground = False
            if event.key == pygame.K_SPACE:
                grav_dir *= -1
                on_ground = False
    velocity_y += gravity*grav_dir
    y += velocity_y
    keys = pygame.key.get_pressed() 
    if keys[pygame.K_LEFT] and x>0+5:
        x-=5
    if keys[pygame.K_RIGHT] and x<800-5:
        x+=5
    window.fill("black")
    ceiling= pygame.Rect(0,0,800,50)
    ground = pygame.Rect(0, 750, 800, 50)
    player = pygame.Rect(x - 10, y - 10, 20, 20)
    if player.colliderect(ground) and grav_dir == 1:
        y = ground.top - 10
        velocity_y = 0
        on_ground = True
    if player.colliderect(ceiling) and grav_dir == -1:
        y = ceiling.bottom + 10
        velocity_y = 0
        on_ground = True
   
    pygame.draw.circle(window, "blue", (x,y ), 10)
    pygame.draw.rect(window, "green", (0,  750, 800, 50))
    pygame.draw.rect(window, "green", (0, 0, 800, 50))
    pygame.display.update()
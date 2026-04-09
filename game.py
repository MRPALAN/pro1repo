try:
    import pygame  # type: ignore
except ImportError:
    print("pygame is not installed. Install it using: pip install pygame")
    exit()

pygame.init()
screen = pygame.display.set_mode((600, 400))

x, y = 300, 200

running = True
while running:
    screen.fill((0,0,0))

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        x -= 5
    if keys[pygame.K_RIGHT]:
        x += 5
    if keys[pygame.K_UP]:
        y -= 5
    if keys[pygame.K_DOWN]:
        y += 5

    pygame.draw.rect(screen, (0,255,0), (x,y,50,50))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.update()

pygame.quit()
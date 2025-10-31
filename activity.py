import random ,pygame, time

# setup pygame window
pygame.init() # background start
screen_size = (800, 600) #(width, height) for the screen
screen = pygame.display.set_mode(screen_size) # makes the screen
pygame.display.set_caption("Square") # window caption

#square stuff
square_position = [400, 300, 50, 50]  # (x, y, w, h) of the square
square_color = (255, 0, 0) # red square

# GAME LOOP!
start_time = time.time()
duration = 0.25
running = True
while running:
    # check all events at this point in time
    # and if one of them is QUIT then set running to false
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                square_position[1] -= 10
            elif event.key == pygame.K_s:
                square_position[1] += 10

            # check if duration is 5 or more
    current_time = time.time()
    if current_time - start_time > duration:
        start_time = current_time
        red_primary = random.randint(0,255)
        green_primary = random.randint(0,255)
        blue_primary = random.randint(0,255)
        square_color = (red_primary, green_primary, blue_primary)

        # square_position[2] = random.randint(10, 100)
        # square_position[3] = square_position[2]



    pygame.draw.rect(screen, square_color, square_position)
    pygame.display.update()
import pygame
import piano

def main():

    #Initilization
    pygame.init()
    pygame.display.set_caption("Theoriously") #Window Name
    resolution = (1300, 800)
    screen = pygame.display.set_mode(resolution) # initializing window

    title = pygame.image.load("src/assets/Title.png").convert_alpha()
    
    
    #"Game" Loop
    running = True 
    while running: #event loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False


        blue = (200, 220, 230)
        #       r,   g,   b
        screen.fill(blue)
        screen.blit(title, (50,50))


        pygame.display.flip()


    
    #Quitting
    pygame.quit()




if __name__ == "__main__":
    main()
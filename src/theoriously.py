import pygame
import piano

class PianoPage:
    def __init__(self):
        pass

class CirclePage:
    def __init__(self):
        pass
            
class MenuPage:
    def __init__(self):
        pygame.display.set_caption("Theoriously") #Window Name
        self.resolution = (1300, 800)
        self.screen = pygame.display.set_mode(self.resolution) # initializing window
        
        self.title = pygame.image.load("src/assets/Title.png").convert_alpha() #Title png

    def run(self):
        blue = (200, 220, 230)
        #       r,   g,   b
        self.screen.fill(blue)
        self.screen.blit(self.title, (50,50))



def main():

    #Initilization
    pygame.init()
    
    page = {
        "menu": MenuPage(),
        "circle": CirclePage(),
        "piano": PianoPage()
    }
    
    #"Game" Loop
    running = True 
    current = "menu"
    while running: #event loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        page[current].run()

        pygame.display.flip()


    
    #Quitting
    pygame.quit()




if __name__ == "__main__":
    main()
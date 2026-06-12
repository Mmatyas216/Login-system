import pygame

SCREENWIDTH = 800
SCREENHEIGHT = 550
TITLE = "Clicker Simulator"
FPS = 60

BGCOLOR = (50, 50, 50)
TEXTCOLOR = (255, 255, 255)
BLACKCOLOR = (0, 0, 0)
INCORRECTCOLOR = (255, 0, 0)
BUTTONSIZE = 150

BUTTONIMAGE = pygame.transform.scale(pygame.image.load("Button.png"), (BUTTONSIZE, BUTTONSIZE))
LOGINIMAGE = pygame.transform.scale(pygame.image.load("LOGIN.png"), (350, 50))
CREATEIMAGE = pygame.transform.scale(pygame.image.load("CREATE.png"), (350, 50))

INPUTIMAGE = pygame.transform.scale(pygame.image.load("INPUT.png"), (350, 50))
TITLEIMAGE = pygame.transform.scale(pygame.image.load("TITLEIMAGE.png"), (722, 51))
WANNAFALSE = pygame.transform.scale(pygame.image.load("WannaFalse.png"), (286, 21))
WANNATRUE = pygame.transform.scale(pygame.image.load("WannaTrue.png"), (286, 21))

LOGINACCONOUT = pygame.transform.scale(pygame.image.load("LoginAcconout.png"), (275, 20))
CREATEACCONOUT = pygame.transform.scale(pygame.image.load("CreateAcconout.png"), (275, 20))
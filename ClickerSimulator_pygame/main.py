import pygame
import json
import time
from settings import *

pygame.init()
window = pygame.display.set_mode((SCREENWIDTH, SCREENHEIGHT))
pygame.display.set_caption(TITLE)

activeInput = None
inputName = ""
inputPassword = ""
wannaSee = False
screenType = "LOGIN"

with open("players.json", "r") as f:
    data = json.load(f)

run = True
logedIn = False
score = 0
canCheck = False
clock = pygame.time.Clock()

class Block:
    def __init__(self, coordinates, size, image):
        self.rect = pygame.Rect(coordinates, size)
        self.image = image

button = Block((-500, int(SCREENHEIGHT / 2 - BUTTONSIZE / 2)), (BUTTONSIZE, BUTTONSIZE), BUTTONIMAGE)
inputNameText = Block((int(SCREENWIDTH / 2 - INPUTIMAGE.get_width() / 2), int(SCREENHEIGHT / 2 - INPUTIMAGE.get_height() / 2 - 85)), INPUTIMAGE.get_size(), INPUTIMAGE)
inputPasswordText = Block((int(SCREENWIDTH / 2 - INPUTIMAGE.get_width() / 2), int(SCREENHEIGHT / 2 - INPUTIMAGE.get_height() / 2)), INPUTIMAGE.get_size(), INPUTIMAGE)
logInButton = Block((int(SCREENWIDTH / 2 - LOGINIMAGE.get_width() / 2), int(SCREENHEIGHT / 2 - LOGINIMAGE.get_height() / 2 + 85)), LOGINIMAGE.get_size(), LOGINIMAGE)
titleImage = Block((int(SCREENWIDTH / 2 - TITLEIMAGE.get_width() / 2), 50), TITLEIMAGE.get_size(), TITLEIMAGE)
wannaSeeImage = Block((inputPasswordText.rect.x, inputPasswordText.rect.y + 60), WANNAFALSE.get_size(), WANNAFALSE)
changeScreenImage = Block((SCREENWIDTH / 2 - CREATEACCONOUT.get_width() / 2, logInButton.rect.y + 60), CREATEACCONOUT.get_size(), CREATEACCONOUT)

def insertName():
    global logedIn, score, inputNameText, inputPasswordText, logInButton, inputName, inputPassword, canCheck, screenType, titleImage
    window.blit(inputNameText.image, inputNameText.rect)
    window.blit(inputPasswordText.image, inputPasswordText.rect)
    window.blit(logInButton.image, logInButton.rect)
    window.blit(wannaSeeImage.image, wannaSeeImage.rect)
    window.blit(changeScreenImage.image, changeScreenImage.rect)
    window.blit(titleImage.image, titleImage.rect)

    font = pygame.font.SysFont("arial", 32)

    if inputName == "" and activeInput != "name":
        nameRender = font.render("USERNAME", True, BLACKCOLOR)
    else:
        nameRender = font.render(inputName, True, BLACKCOLOR)
    window.blit(nameRender, (inputNameText.rect.x + 10, inputNameText.rect.y + 10))

    if inputPassword == "" and activeInput != "password":
        passwordRender = font.render("PASSWORD", True, BLACKCOLOR)
    else:
        if wannaSee:
            passwordRender = font.render(inputPassword, True, BLACKCOLOR)
        else:
            passwordRender = font.render("*" * len(inputPassword), True, BLACKCOLOR)
    window.blit(passwordRender, (inputPasswordText.rect.x + 10, inputPasswordText.rect.y + 10))

    if canCheck:
        if screenType == "LOGIN":
            if inputName in data["players"] and data["players"][inputName]["password"] == inputPassword:
                logedIn = True
                canCheck = False
                score = data["players"][inputName]["score"]
                button.rect.x = int(SCREENWIDTH / 2 - BUTTONSIZE / 2)
                inputNameText.rect.x = -500
                inputPasswordText.rect.x = -500
                logInButton.rect.x = -500
            elif inputName == "" and inputPassword == "":
                logedIn = False
                canCheck = False
                string = "Enter a name and a password!"
                font = pygame.font.SysFont("arial", 33)
                render = font.render(string, True, INCORRECTCOLOR)
                center = render.get_rect(center=(SCREENWIDTH / 2, 475))
                window.blit(render, center)
                pygame.display.update()
                time.sleep(3)
            elif inputName == "":
                logedIn = False
                canCheck = False
                string = "Enter a name!"
                font = pygame.font.SysFont("arial", 33)
                render = font.render(string, True, INCORRECTCOLOR)
                center = render.get_rect(center=(SCREENWIDTH / 2, 475))
                window.blit(render, center)
                pygame.display.update()
                time.sleep(3)
            elif inputPassword == "":
                canCheck = False
                string = "Enter a password!"
                font = pygame.font.SysFont("arial", 33)
                render = font.render(string, True, INCORRECTCOLOR)
                center = render.get_rect(center=(SCREENWIDTH / 2, 475))
                window.blit(render, center)
                pygame.display.update()
                time.sleep(3)
            elif inputName in data["players"] and data["players"][inputName]["password"] != inputPassword:
                canCheck = False
                string = "Wrong password!"
                font = pygame.font.SysFont("arial", 33)
                render = font.render(string, True, INCORRECTCOLOR)
                center = render.get_rect(center=(SCREENWIDTH / 2, 475))
                window.blit(render, center)
                pygame.display.update()
                time.sleep(3)
            elif inputName not in data["players"]:
                canCheck = False
                string = "Acconout does not exist!"
                font = pygame.font.SysFont("arial", 33)
                render = font.render(string, True, INCORRECTCOLOR)
                center = render.get_rect(center=(SCREENWIDTH / 2, 475))
                window.blit(render, center)
                pygame.display.update()
                time.sleep(3)
        else:
            if inputName in data["players"]:
                canCheck = False
                string = "Acconout already exists!"
                font = pygame.font.SysFont("arial", 33)
                render = font.render(string, True, INCORRECTCOLOR)
                center = render.get_rect(center=(SCREENWIDTH / 2, 475))
                window.blit(render, center)
                pygame.display.update()
                time.sleep(3)
            else:
                data["players"][inputName] = {
                    "password": inputPassword,
                    "score": 0
                }
                logedIn = True
                canCheck = False
                button.rect.x = int(SCREENWIDTH / 2 - BUTTONSIZE / 2)
                inputNameText.rect.x = -500
                inputPasswordText.rect.x = -500
                logInButton.rect.x = -500
                wannaSeeImage.rect.x = -500

def draw():
    window.fill(BGCOLOR)
    if logedIn:
        window.blit(button.image, button.rect)
        font = pygame.font.SysFont("arial", 64)
        render = font.render(str(score), True, TEXTCOLOR)
        window.blit(render, (5, 5))
    else:
        insertName()

        window.blit(titleImage.image, titleImage.rect)

while run:
    draw()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONUP:
            if button.rect.collidepoint(event.pos):
                if logedIn:
                    score += 1
                    data["players"][inputName]["score"] = score
                    with open("players.json", "w") as f:
                        json.dump(data, f, indent=4)
            elif logInButton.rect.collidepoint(event.pos):
                canCheck = True
            elif inputNameText.rect.collidepoint(event.pos) and activeInput != "name":
                activeInput = "name"
                inputPasswordText.rect.size = (350, 50)
                inputPasswordText.image = pygame.transform.scale(inputPasswordText.image, (350, 50))
                inputPasswordText.rect.x = SCREENWIDTH / 2 - inputPasswordText.rect.width / 2
                inputPasswordText.rect.y = SCREENHEIGHT / 2 - inputPasswordText.rect.height / 2

                inputNameText.rect.size = (385, 55)
                inputNameText.image = pygame.transform.scale(inputNameText.image, (385, 55))
                inputNameText.rect.x = SCREENWIDTH / 2 - inputNameText.rect.width / 2
                inputNameText.rect.y = SCREENHEIGHT / 2 - inputNameText.rect.height / 2 - 85

            elif inputPasswordText.rect.collidepoint(event.pos) and activeInput != "password":
                activeInput = "password"
                inputNameText.rect.size = (350, 50)
                inputNameText.image = pygame.transform.scale(inputNameText.image, (350, 50))
                inputNameText.rect.x = SCREENWIDTH / 2 - inputNameText.rect.width / 2
                inputNameText.rect.y = SCREENHEIGHT / 2 - inputNameText.rect.height / 2 - 85

                inputPasswordText.rect.size = (385, 55)
                inputPasswordText.image = pygame.transform.scale(inputPasswordText.image, (385, 55))
                inputPasswordText.rect.x = SCREENWIDTH / 2 - inputPasswordText.rect.width / 2
                inputPasswordText.rect.y = SCREENHEIGHT / 2 - inputPasswordText.rect.height / 2 
            elif wannaSeeImage.rect.collidepoint(event.pos):
                if not wannaSee:
                    wannaSee = True
                    wannaSeeImage.image = WANNATRUE
                else:
                    wannaSee = False
                    wannaSeeImage.image = WANNAFALSE
            elif changeScreenImage.rect.collidepoint(event.pos):
                if screenType == "LOGIN":
                    screenType = "CREATE"
                    changeScreenImage.image = LOGINACCONOUT
                    logInButton.image = CREATEIMAGE
                else:
                    screenType = "LOGIN"
                    changeScreenImage.image = CREATEACCONOUT
                    logInButton.image = LOGINIMAGE
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                canCheck = True
            elif activeInput == "name":
                if event.key == pygame.K_BACKSPACE:
                    inputName = inputName[:-1]
                else:
                    inputName += event.unicode
            elif activeInput == "password":
                if event.key == pygame.K_BACKSPACE:
                    inputPassword = inputPassword[:-1]
                else:
                    inputPassword += event.unicode
                

    pygame.display.update()
    clock.tick(FPS)

pygame.quit()
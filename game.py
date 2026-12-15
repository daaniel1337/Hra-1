import os
import math
import random
import pygame
import time

def run_game():
    
    global bandage_on_injury
    global bandage_not_on_injury
    global x
    global y

    pygame.init()

    bandage_on_injury = False

    screen_x = 1000
    screen_y = 800

    screen = pygame.display.set_mode((screen_x, screen_y))
    pygame.display.set_caption("hra")


    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    TEXTURES_DIR = os.path.join(BASE_DIR, "textures")

    patient = pygame.image.load(os.path.join(TEXTURES_DIR, "patient_detailed.png")).convert_alpha()
    inj_mass_bleed = pygame.image.load(os.path.join(TEXTURES_DIR, "injury_massive_bleeding.png")).convert_alpha()
    patient_resised = pygame.transform.scale(patient, (300, 660))
    rolled_up_bandage = pygame.image.load(os.path.join(TEXTURES_DIR, "rolled_up_bandage.png")).convert_alpha()
    text_font = pygame.font.SysFont("Arial", 30)

    screen_center = screen_x / 2

    def mass_inj_place(body_part:str = "nothing", side:str = "nothing"):
        global bp_place
        global side_place

        body_parts = ["crotch", "thigh", "shin", "shoulder", "biceps", "forearm", "neck"]
        if body_part in body_parts:
            bp_place = body_part
        else:
            bp_place = random.choice(body_parts)

        if side == "left":
            side_place = "left"
        elif side == "right":
            side_place = "right"
        else:
            side_place = random.choice(["left", "right"])


    def mass_inj_poss(bp_place:str, side_place:str, center:int):
        global inj_poss_x
        global inj_poss_y
        global inj_mass_bleed_real
        global bandage_on_injury
        global bandage_not_on_injury
        global x
        global y

        body_parts = ["crotch", "thigh", "shin", "shoulder", "biceps", "forearm", "neck"]

        # Každá červená čára je úsečka (x_start, y_start) -> (x_end, y_end).
        # x = vzdálenost od středu těla (symetrie se řeší níže pomocí l_r)
        # y = absolutní pozice na obrazovce
        # Hodnoty jsou už přepočítané na zmenšený obrázek (300x660, střed 500,400).
        #               crotch  thigh  shin  shoulder  biceps  forearm  neck
        x_start = [       0,     15,    24,    17,       54,     74,     17 ]
        y_start = [     372,    399,   503,   197,      219,    319,    180 ]
        x_end   = [      15,     24,    22,    54,       74,     93,     17 ]
        y_end   = [     399,    503,   639,   219,      319,    387,    197 ]

        i = body_parts.index(bp_place)

        # náhodný bod na úsečce (t = 0 začátek, t = 1 konec)
        t = random.random()
        x_possition = x_start[i] + t * (x_end[i] - x_start[i])
        y_possition = y_start[i] + t * (y_end[i] - y_start[i])

        if side_place == "right":
            l_r = 1
            inj_mass_bleed_real = pygame.transform.flip(inj_mass_bleed, True, False)
        else:
            l_r = -1
            inj_mass_bleed_real = inj_mass_bleed

        inj_poss_x = center + x_possition * l_r
        inj_poss_y = y_possition

        bandage_on_injury = False
        bandage_not_on_injury = True
        x = 100
        y = 100
        
        

    def reset_injury():
        global thigh_inj_poss_x
        global thigh_inj_poss_y
        global inj_mass_bleed_real
        global bandage_on_injury
        global bandage_not_on_injury
        global x
        global y
        side_possition = random.randint(0,1)
        x_possition = random.randint(1,10)
        y_possition = x_possition * 6
        thighs = 420
        center = 500
        thigh = 15
        if side_possition == 0:
            l_r = 1
            inj_mass_bleed_real = pygame.transform.flip(inj_mass_bleed, True, False)
        else:
            l_r = -1
            inj_mass_bleed_real = inj_mass_bleed
        thigh_inj_poss_x = center + (x_possition + thigh) * l_r
        thigh_inj_poss_y = y_possition + thighs

        bandage_on_injury = False
        bandage_not_on_injury = True
        x = 100
        y = 100

    mass_inj_place()
    mass_inj_poss(bp_place, side_place, screen_center)


    clock = pygame.time.Clock()

    running = True



    offset_x = 0
    offset_y = 0

    text_reset = text_font.render("Resetovat", True, (255, 255, 255))

    dragging = "false"
    rolled_up_bandage_rect = rolled_up_bandage.get_rect(topleft=(x, y))

    game_state = "game"
    while running:
        button_injury_reset = pygame.Rect(80, 700, 400, 100)
        button_place_bandage = pygame.Rect(inj_poss_x - 18, inj_poss_y - 22, 36, 43)



        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_injury_reset.collidepoint(event.pos):
                    mass_inj_place()
                    mass_inj_poss(bp_place, side_place, screen_center)


            if event.type == pygame.MOUSEBUTTONDOWN:
                if rolled_up_bandage_rect.collidepoint(event.pos) and bandage_not_on_injury:
                    dragging = True
                    offset_x = x - event.pos[0]
                    offset_y = y - event.pos[1]
                
            if event.type == pygame.MOUSEBUTTONUP:
                dragging = False
                if button_place_bandage.collidepoint(event.pos):
                    bandage_on_injury = True
                    bandage_not_on_injury = False

            if event.type == pygame.MOUSEMOTION and dragging:
                x = event.pos[0] + offset_x
                y = event.pos[1] + offset_y
        rolled_up_bandage_rect = rolled_up_bandage.get_rect(topleft=(x, y))
        
        if game_state == "game":
            screen.fill((180, 30, 50))
            screen.blit(patient_resised, patient_resised.get_rect(center=(500, 400)))
            screen.blit(inj_mass_bleed_real, inj_mass_bleed_real.get_rect(center=(inj_poss_x, inj_poss_y)))
            pygame.draw.rect(screen, (0, 0, 0), (80, 700, 400, 100))
            screen.blit(text_reset, (80, 700))
        if bandage_not_on_injury == True:
            screen.blit(rolled_up_bandage, rolled_up_bandage_rect)
        if bandage_on_injury == True:
            screen.blit(rolled_up_bandage, rolled_up_bandage.get_rect(center=(inj_poss_x, inj_poss_y)))

        else:
            pass




        pygame.display.flip()


        clock.tick(60)

    pygame.quit()
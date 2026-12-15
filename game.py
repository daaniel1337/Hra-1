
import os
import math
import random
import pygame
import time


def run_game():

    # Globální proměnné, které určují stav obvazu a jeho pozici
    global bandage_on_injury
    global bandage_not_on_injury
    global x
    global y

    # Inicializace knihovny Pygame
    pygame.init()

    # Na začátku hry není zranění obvázané
    bandage_on_injury = False

    # Nastavení rozměrů herního okna
    screen_x = 1000
    screen_y = 800

    screen = pygame.display.set_mode((screen_x, screen_y))
    pygame.display.set_caption("hra")

    # Zjištění cesty ke složce, ve které se nachází tento soubor
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    # Vytvoření cesty ke složce s texturami
    TEXTURES_DIR = os.path.join(BASE_DIR, "textures")

    # Načtení obrázků používaných ve hře
    patient = pygame.image.load(os.path.join(TEXTURES_DIR, "patient_detailed.png")).convert_alpha()
    inj_mass_bleed = pygame.image.load(os.path.join(TEXTURES_DIR, "injury_massive_bleeding.png")).convert_alpha()
    patient_resised = pygame.transform.scale(patient, (300, 660))
    rolled_up_bandage = pygame.image.load(os.path.join(TEXTURES_DIR, "rolled_up_bandage.png")).convert_alpha()

    # Nastavení fontu pro text ve hře
    text_font = pygame.font.SysFont("Arial", 30)

    # Zjištění středu obrazovky na ose X
    screen_center = screen_x / 2

    # Funkce vybere část těla a stranu, na které se objeví zranění
    def mass_inj_place(body_part: str = "nothing", side: str = "nothing"):

        global bp_place
        global side_place

        # Seznam částí těla, na kterých může vzniknout zranění
        body_parts = ["crotch", "thigh", "shin", "shoulder", "biceps", "forearm", "neck"]

        # Pokud byla zadána platná část těla, použije se
        # Jinak se náhodně vybere jedna část těla
        if body_part in body_parts:
            bp_place = body_part
        else:
            bp_place = random.choice(body_parts)

        # Určení strany těla
        if side == "left":
            side_place = "left"
        elif side == "right":
            side_place = "right"
        else:
            # Pokud strana nebyla zadána, vybere se náhodně
            side_place = random.choice(["left", "right"])


    # Funkce vypočítá přesnou pozici zranění na obrazovce
    def mass_inj_poss(bp_place: str, side_place: str, center: int):

        global inj_poss_x
        global inj_poss_y
        global inj_mass_bleed_real
        global bandage_on_injury
        global bandage_not_on_injury
        global x
        global y

        # Seznam částí těla
        body_parts = ["crotch", "thigh", "shin", "shoulder", "biceps", "forearm", "neck"]

        # Souřadnice začátků a konců úseček pro jednotlivé části těla
        # Podle těchto souřadnic se určuje oblast, kde může být zranění
                # Každá červená čára je úsečka (x_start, y_start) -> (x_end, y_end).
        # x = vzdálenost od středu těla (symetrie se řeší níže pomocí l_r)
        # y = absolutní pozice na obrazovce
        # Hodnoty jsou už přepočítané na zmenšený obrázek (300x660, střed 500,400).
        #               crotch  thigh  shin  shoulder  biceps  forearm  neck
        x_start = [       0,     15,    24,    17,       54,     74,     17 ]
        y_start = [     372,    399,   503,   197,      219,    319,    180 ]
        x_end   = [      15,     24,    22,    54,       74,     93,     17 ]
        y_end   = [     399,    503,   639,   219,      319,    387,    197 ]

        # Zjištění pořadí vybrané části těla v seznamu
        i = body_parts.index(bp_place)

        # Náhodný výběr bodu na úsečce
        # Hodnota t určuje, jak daleko bude bod od začátku úsečky
        t = random.random()

        x_possition = x_start[i] + t * (x_end[i] - x_start[i])
        y_possition = y_start[i] + t * (y_end[i] - y_start[i])

        # Podle vybrané strany se určí orientace obrázku zranění
        if side_place == "right":
            l_r = 1

            # Převrácení obrázku vodorovně
            inj_mass_bleed_real = pygame.transform.flip(inj_mass_bleed, True, False)
        else:
            l_r = -1

            # Použití původního obrázku
            inj_mass_bleed_real = inj_mass_bleed

        # Výpočet konečné pozice zranění
        inj_poss_x = center + x_possition * l_r
        inj_poss_y = y_possition

        # Nastavení počátečního stavu obvazu
        bandage_on_injury = False
        bandage_not_on_injury = True

        # Nastavení počáteční pozice obvazu
        x = 100
        y = 100


    # Funkce pro vytvoření nového zranění na stehně
    # V aktuálním kódu se tato funkce nikde nevolá
    def reset_injury():

        global thigh_inj_poss_x
        global thigh_inj_poss_y
        global inj_mass_bleed_real
        global bandage_on_injury
        global bandage_not_on_injury
        global x
        global y

        # Náhodný výběr strany těla
        side_possition = random.randint(0, 1)

        # Náhodný výběr pozice zranění
        x_possition = random.randint(1, 10)
        y_possition = x_possition * 6

        # Základní souřadnice stehna a středu obrazovky
        thighs = 420
        center = 500
        thigh = 15

        # Určení strany a otočení obrázku zranění
        if side_possition == 0:
            l_r = 1
            inj_mass_bleed_real = pygame.transform.flip(inj_mass_bleed, True, False)
        else:
            l_r = -1
            inj_mass_bleed_real = inj_mass_bleed

        # Výpočet souřadnic nového zranění
        thigh_inj_poss_x = center + (x_possition + thigh) * l_r
        thigh_inj_poss_y = y_possition + thighs

        # Obnovení stavu obvazu
        bandage_on_injury = False
        bandage_not_on_injury = True

        # Nastavení nové počáteční pozice obvazu
        x = 100
        y = 100


    # Zavolání funkcí pro náhodný výběr zranění
    mass_inj_place()
    mass_inj_poss(bp_place, side_place, screen_center)

    # Vytvoření hodin pro omezení FPS
    clock = pygame.time.Clock()

    # Proměnná určující, jestli hra běží
    running = True

    # Offset uchovává rozdíl mezi pozicí myši a levým horním rohem obvazu
    offset_x = 0
    offset_y = 0

    # Vykreslení textu na tlačítko resetování
    text_reset = text_font.render("Resetovat", True, (255, 255, 255))

    # Určení, jestli hráč právě přetahuje obvaz
    dragging = "false"

    # Vytvoření obdélníku podle aktuální pozice obvazu
    rolled_up_bandage_rect = rolled_up_bandage.get_rect(topleft=(x, y))

    # Nastavení herního stavu
    game_state = "game"

    # Hlavní herní smyčka
    while running:

        # Vytvoření tlačítka pro nové zranění
        button_injury_reset = pygame.Rect(80, 700, 400, 100)

        # Vytvoření oblasti, kam musí hráč umístit obvaz
        button_place_bandage = pygame.Rect(
            inj_poss_x - 18,
            inj_poss_y - 22,
            36,
            43
        )

        # Zpracování událostí (myš, klávesnice, zavření okna)
        for event in pygame.event.get():

            # Ukončení hry při zavření okna
            if event.type == pygame.QUIT:
                running = False

            # Kontrola kliknutí myší
            if event.type == pygame.MOUSEBUTTONDOWN:

                # Pokud hráč klikne na resetovací tlačítko,
                # vytvoří se nové náhodné zranění
                if button_injury_reset.collidepoint(event.pos):
                    mass_inj_place()
                    mass_inj_poss(bp_place, side_place, screen_center)

            # Kontrola, jestli hráč klikl na obvaz
            if event.type == pygame.MOUSEBUTTONDOWN:

                # Obvaz lze chytit pouze tehdy, pokud ještě není použitý
                if rolled_up_bandage_rect.collidepoint(event.pos) and bandage_not_on_injury:
                    dragging = True

                    # Uložení rozdílu mezi pozicí obvazu a kurzorem
                    offset_x = x - event.pos[0]
                    offset_y = y - event.pos[1]

            # Kontrola puštění tlačítka myši
            if event.type == pygame.MOUSEBUTTONUP:

                # Ukončení přetahování obvazu
                dragging = False

                # Kontrola, jestli byl obvaz puštěn na zranění
                if button_place_bandage.collidepoint(event.pos):
                    bandage_on_injury = True
                    bandage_not_on_injury = False

            # Pokud se myš pohybuje a obvaz je chycený,
            # mění se jeho souřadnice podle kurzoru
            if event.type == pygame.MOUSEMOTION and dragging:
                x = event.pos[0] + offset_x
                y = event.pos[1] + offset_y

        # Aktualizace obdélníku obvazu podle jeho aktuální pozice
        rolled_up_bandage_rect = rolled_up_bandage.get_rect(topleft=(x, y))

        # Vykreslení herního prostředí
        if game_state == "game":

            # Vyplnění pozadí obrazovky
            screen.fill((180, 30, 50))

            # Vykreslení pacienta doprostřed obrazovky
            screen.blit(
                patient_resised,
                patient_resised.get_rect(center=(500, 400))
            )

            # Vykreslení zranění na vypočítané pozici
            screen.blit(
                inj_mass_bleed_real,
                inj_mass_bleed_real.get_rect(center=(inj_poss_x, inj_poss_y))
            )

            # Vykreslení černého resetovacího tlačítka
            pygame.draw.rect(screen, (0, 0, 0), (80, 700, 400, 100))

            # Vykreslení textu resetovacího tlačítka
            screen.blit(text_reset, (80, 700))

        # Pokud obvaz ještě není použitý, vykreslí se na jeho aktuální pozici
        if bandage_not_on_injury == True:
            screen.blit(rolled_up_bandage, rolled_up_bandage_rect)

        # Pokud hráč obvaz správně umístil, vykreslí se přímo na zranění
        if bandage_on_injury == True:
            screen.blit(
                rolled_up_bandage,
                rolled_up_bandage.get_rect(center=(inj_poss_x, inj_poss_y))
            )
        else:
            pass

        # Aktualizace obrazovky
        pygame.display.flip()

        # Omezení hry na 60 snímků za sekundu
        clock.tick(60)

    # Ukončení knihovny Pygame
    pygame.quit()


import os
import math
import random
import pygame
import time
from game import run_game


def run_menu():

    # Inicializace knihovny Pygame
    pygame.init()

    # Vytvoření herního okna o velikosti 1000 × 800 pixelů
    screen = pygame.display.set_mode((1000, 800))

    # Nastavení názvu okna
    pygame.display.set_caption("hra")

    # Načtení obrázků používaných v hlavním menu
    jabko = pygame.image.load("textures/jabko.png").convert_alpha()
    hlavni_menu = pygame.image.load("textures/hlavni_menu.png").convert_alpha()

    # Změna velikosti obrázku s názvem hry
    game_name = pygame.transform.scale(hlavni_menu, (700, 150))

    # Vytvoření fontů pro texty v menu
    font_main_menu = pygame.font.SysFont("Arial", 40)
    font_options_menu = pygame.font.SysFont("Arial", 80)

    # Vykreslení jednotlivých textů v bílé barvě
    text_play = font_main_menu.render("Hrát", True, (255, 255, 255))
    text_options = font_main_menu.render("Nastavení", True, (255, 255, 255))
    text_exit_game = font_main_menu.render("Odejít ze hry", True, (255, 255, 255))
    text_back_to_menu = font_main_menu.render("Vrátit se do hlavního menu", True, (255, 255, 255))
    text_options_menu = font_options_menu.render("Nastavení", True, (255, 255, 255))

    # Vytvoření obdélníků, které určují pozici a velikost tlačítek
    button_play = pygame.Rect(80, 300, 250, 60)
    button_options = pygame.Rect(80, 400, 250, 60)
    button_exit_game = pygame.Rect(80, 500, 250, 60)
    button_go_to_menu = pygame.Rect(80, 700, 500, 60)

    # Vytvoření hodin pro omezení počtu snímků za sekundu
    clock = pygame.time.Clock()

    # Proměnná, která určuje, jestli program stále běží
    running = True

    # Výpis zprávy do konzole při spuštění hry
    print("HRA SE SPOUSTI")

    # Určení aktuální obrazovky
    # Možné stavy jsou menu, options a game
    game_state = "menu"

    # Hlavní smyčka menu, která běží, dokud není hra ukončena
    while running:

        # Zpracování událostí, například kliknutí myší nebo zavření okna
        for event in pygame.event.get():

            # Pokud hráč zavře okno, ukončí se hlavní smyčka
            if event.type == pygame.QUIT:
                running = False

            # Kontrola kliknutí levým tlačítkem myši
            if event.type == pygame.MOUSEBUTTONDOWN:

                # Pokud hráč klikne na tlačítko Hrát,
                # změní se herní stav na game
                if button_play.collidepoint(event.pos):
                    game_state = "game"

                # Pokud hráč klikne na Nastavení,
                # zobrazí se obrazovka nastavení
                if button_options.collidepoint(event.pos):
                    game_state = "options"

                # Pokud hráč klikne na návrat do menu,
                # zobrazí se hlavní menu
                if button_go_to_menu.collidepoint(event.pos):
                    game_state = "menu"

                # Pokud hráč klikne na Odejít ze hry,
                # program se ukončí
                if button_exit_game.collidepoint(event.pos):
                    running = False

        # Kontrola, která obrazovka se má aktuálně zobrazit
        if game_state == "menu":

            # Vyplnění pozadí hlavního menu červenou barvou
            screen.fill((180, 30, 50))

            # Vykreslení černého obdélníku pod názvem hry
            pygame.draw.rect(screen, (0, 0, 0), (300, 60, 400, 100))

            # Vykreslení obrázku s názvem hry
            screen.blit(game_name, (150, 60))

            # Vykreslení jednotlivých položek hlavního menu
            screen.blit(text_play, (80, 300))
            screen.blit(text_options, (80, 400))
            screen.blit(text_exit_game, (80, 500))

        # Pokud je aktivní obrazovka nastavení
        elif game_state == "options":

            # Vyplnění pozadí obrazovky
            screen.fill((180, 30, 50))

            # Vykreslení nadpisu Nastavení doprostřed obrazovky
            screen.blit(
                text_options_menu,
                text_options_menu.get_rect(center=(500, 150))
            )

            # Vykreslení možnosti návratu do hlavního menu
            screen.blit(text_back_to_menu, (80, 700))

        # Pokud není aktivní menu ani nastavení,
        # spustí se samotná hra pomocí funkce run_game()
        else:
            run_game()

        # Aktualizace obrazovky, aby se zobrazily všechny změny
        pygame.display.flip()

        # Omezení rychlosti menu na 60 snímků za sekundu
        clock.tick(60)

    # Ukončení knihovny Pygame po zavření menu
    pygame.quit()

import os
import math
import random
import pygame
import time
from game import run_game

def run_menu():
    pygame.init()


    screen = pygame.display.set_mode((1000, 800))
    pygame.display.set_caption("hra")

    jabko = pygame.image.load("textures/jabko.png").convert_alpha()
    hlavni_menu = pygame.image.load("textures/hlavni_menu.png").convert_alpha()


    game_name = pygame.transform.scale(hlavni_menu, (700, 150))

    font_main_menu = pygame.font.SysFont("Arial", 40)
    font_options_menu = pygame.font.SysFont("Arial", 80)

    text_play = font_main_menu.render("Hrát", True, (255, 255, 255))
    text_options = font_main_menu.render("Nastavení", True, (255, 255, 255))
    text_exit_game = font_main_menu.render("Odejít ze hry", True, (255, 255, 255))
    text_back_to_menu = font_main_menu.render("Vrátit se do hlavního menu", True, (255, 255, 255))
    text_options_menu = font_options_menu.render("Nastavení", True, (255, 255, 255))

    button_play = pygame.Rect(80, 300, 250, 60)
    button_options = pygame.Rect(80, 400, 250, 60)
    button_exit_game = pygame.Rect(80, 500, 250, 60)
    button_go_to_menu = pygame.Rect(80, 700, 500, 60)


    clock = pygame.time.Clock()

    running = True

    print("HRA SE SPOUSTI")
    # MAIN MENU
    game_state = "menu"
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_play.collidepoint(event.pos):
                    game_state = "game"

                if button_options.collidepoint(event.pos):
                    game_state = "options"

                if button_go_to_menu.collidepoint(event.pos):
                    game_state = "menu"

                if button_exit_game.collidepoint(event.pos):
                    running = False

        if game_state == "menu":
            screen.fill((180, 30, 50))
            pygame.draw.rect(screen, (0, 0, 0), (300, 60, 400, 100))

            screen.blit(game_name, (150, 60))

            screen.blit(text_play, (80, 300))
            screen.blit(text_options, (80, 400))
            screen.blit(text_exit_game, (80, 500))

        elif game_state == "options":
            screen.fill((180, 30, 50))
            screen.blit(text_options_menu, text_options_menu.get_rect(center=(500, 150)))
            screen.blit(text_back_to_menu, (80, 700))
        else:
            run_game()
    



        pygame.display.flip()


        clock.tick(60)

    pygame.quit()




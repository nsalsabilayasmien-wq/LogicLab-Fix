import pygame
from config import *
from states import *

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AlgoQuest")
clock = pygame.time.Clock()

font_title = pygame.font.SysFont("arial", 44, bold=True)
font_text = pygame.font.SysFont("arial", 24)
font_small = pygame.font.SysFont("arial", 18)

colors = (NAVY, LIGHT, GOLD, WHITE, GRAY, GREEN, RED)
fonts = (font_title, font_text, font_small)

levels = [
    {"id": 1, "title": "Basic Flow", "question": "Apa urutan dasar alur program?", "answer": "sequence"},
    {"id": 2, "title": "Variable Lab", "question": "Apa tempat menyimpan nilai yang bisa berubah?", "answer": "variable"},
    {"id": 3, "title": "Decision Gate", "question": "Struktur percabangan yang umum dipakai di Python?", "answer": "if else"},
    {"id": 4, "title": "Array Arena", "question": "Nama struktur kumpulan data di Python?", "answer": "list"},
    {"id": 5, "title": "Function Forge", "question": "Fungsi yang dibuat sendiri disebut?", "answer": "user defined function"},
    {"id": 6, "title": "Loop Master", "question": "Loop yang berjalan selama kondisi benar?", "answer": "while"},
]

game = create_game()
buttons = build_buttons(game, font_text, LIGHT, GOLD, WHITE)
buttons["menu"][2].action = lambda: pygame.event.post(pygame.event.Event(pygame.QUIT))
buttons["challenge"][0].action = lambda: submit_answer(game, levels)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif game["state"] == STATE_MENU:
            handle_menu_event(event, buttons["menu"])
        elif game["state"] == STATE_LEVELS:
            handle_levels_event(event, game, levels)
            for b in buttons["levels"]:
                b.handle(event)
        elif game["state"] == STATE_MATERIAL:
            handle_material_event(event, game)
            for b in buttons["material"]:
                b.handle(event)
        elif game["state"] == STATE_CHALLENGE:
            handle_challenge_event(event, game, levels)
            for b in buttons["challenge"]:
                b.handle(event)
        elif game["state"] == STATE_RESULT:
            handle_result_event(event, game)
            for b in buttons["result"]:
                b.handle(event)
        elif game["state"] == STATE_HELP:
            handle_help_event(event, game)
            for b in buttons["help"]:
                b.handle(event)

    draw_current_state(screen, game, levels, colors, fonts, buttons)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
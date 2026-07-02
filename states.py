import pygame
from ui import Button, draw_text, draw_header

STATE_MENU = "menu"
STATE_LEVELS = "levels"
STATE_MATERIAL = "material"
STATE_CHALLENGE = "challenge"
STATE_RESULT = "result"
STATE_HELP = "help"

def create_game():
    return {
        "state": STATE_MENU,
        "player_name": "",
        "score": 0,
        "current_level": 1,
        "level_unlocked": 1,
        "answer_input": "",
        "message": "",
    }

def set_state(game, new_state):
    game["state"] = new_state

def validate_answer(user_text, correct):
    return user_text.strip().lower() == correct.strip().lower()

def reset_challenge(game):
    game["answer_input"] = ""
    game["message"] = ""

def open_level(game, level_id):
    game["current_level"] = level_id
    reset_challenge(game)
    set_state(game, STATE_MATERIAL)

def finish_level(game):
    game["score"] += 10
    game["level_unlocked"] = max(game["level_unlocked"], game["current_level"] + 1)
    set_state(game, STATE_RESULT)

def submit_answer(game, levels):
    if validate_answer(game["answer_input"], levels[game["current_level"] - 1]["answer"]):
        game["message"] = "Benar! Level selesai."
        finish_level(game)
    else:
        game["message"] = "Masih salah, coba lagi."

def build_buttons(game, font_text, light, gold, white):
    return {
        "menu": [
            Button(80, 220, 260, 55, "Start Game", lambda: set_state(game, STATE_LEVELS), font_text, light, gold, white),
            Button(80, 290, 260, 55, "Help", lambda: set_state(game, STATE_HELP), font_text, light, gold, white),
            Button(80, 360, 260, 55, "Quit", lambda: None, font_text, light, gold, white),
        ],
        "levels": [
            Button(80, 620, 180, 50, "Back", lambda: set_state(game, STATE_MENU), font_text, light, gold, white),
        ],
        "material": [
            Button(820, 520, 180, 55, "Continue", lambda: set_state(game, STATE_CHALLENGE), font_text, light, gold, white),
            Button(80, 520, 180, 55, "Back", lambda: set_state(game, STATE_LEVELS), font_text, light, gold, white),
        ],
        "challenge": [
            Button(95, 400, 160, 50, "Submit", lambda: None, font_text, light, gold, white),
            Button(270, 400, 160, 50, "Back", lambda: set_state(game, STATE_LEVELS), font_text, light, gold, white),
        ],
        "result": [
            Button(95, 360, 180, 55, "Next Level", lambda: set_state(game, STATE_LEVELS), font_text, light, gold, white),
            Button(290, 360, 180, 55, "Main Menu", lambda: set_state(game, STATE_MENU), font_text, light, gold, white),
        ],
        "help": [
            Button(95, 520, 180, 55, "Back", lambda: set_state(game, STATE_MENU), font_text, light, gold, white),
        ],
    }

def draw_menu(surface, game, colors, fonts):
    navy, light, gold, white = colors
    font_title, font_text, font_small = fonts
    surface.fill(navy)
    draw_header(surface, draw_text, light, gold, white, font_title, font_small)
    pygame.draw.rect(surface, light, (70, 180, 360, 430), border_radius=20)
    draw_text(surface, "Dashboard", 95, 195, font_text, gold)
    draw_text(surface, f"Player: {game['player_name'] or '-'}", 95, 240, font_text, white)
    draw_text(surface, f"Score: {game['score']}", 95, 275, font_text, white)
    draw_text(surface, f"Unlocked Level: {game['level_unlocked']}", 95, 310, font_text, white)

def draw_levels(surface, game, levels, colors, fonts):
    navy, light, gold, white, gray, green, red = colors
    font_title, font_text, font_small = fonts
    surface.fill(navy)
    draw_header(surface, draw_text, light, gold, white, font_title, font_small)
    draw_text(surface, "Select Level", 80, 180, font_text, gold)
    y = 235
    for lv in levels:
        status = "Open" if lv["id"] <= game["level_unlocked"] else "Locked"
        color = green if lv["id"] <= game["level_unlocked"] else gray
        pygame.draw.rect(surface, light, (80, y, 620, 52), border_radius=12)
        draw_text(surface, f"Level {lv['id']} - {lv['title']} [{status}]", 100, y + 13, font_text, color)
        y += 66

def draw_material(surface, game, levels, colors, fonts):
    navy, light, gold, white, gray, green, red = colors
    font_title, font_text, font_small = fonts
    materials = {
        1: "Sequence: program berjalan langkah demi langkah.",
        2: "Variable: tempat menyimpan nilai yang bisa berubah.",
        3: "If-else: memilih aksi berdasarkan kondisi.",
        4: "List: kumpulan data dalam satu variabel.",
        5: "Function: built-in dan user-defined function.",
        6: "Looping: pengulangan untuk efisiensi program.",
    }
    lv = levels[game["current_level"] - 1]
    surface.fill(navy)
    draw_header(surface, draw_text, light, gold, white, font_title, font_small)
    pygame.draw.rect(surface, light, (70, 180, 960, 420), border_radius=20)
    draw_text(surface, f"Level {lv['id']} - {lv['title']}", 95, 200, font_text, gold)
    draw_text(surface, materials[game["current_level"]], 95, 255, font_text, white)

def draw_challenge(surface, game, levels, colors, fonts):
    navy, light, gold, white, gray, green, red = colors
    font_title, font_text, font_small = fonts
    lv = levels[game["current_level"] - 1]
    surface.fill(navy)
    draw_header(surface, draw_text, light, gold, white, font_title, font_small)
    pygame.draw.rect(surface, light, (70, 180, 960, 420), border_radius=20)
    draw_text(surface, f"Challenge - {lv['title']}", 95, 200, font_text, gold)
    draw_text(surface, lv["question"], 95, 260, font_text, white)
    pygame.draw.rect(surface, white, (95, 330, 550, 48), border_radius=10)
    placeholder = game["answer_input"] if game["answer_input"] else "Ketik jawaban di sini..."
    draw_text(surface, placeholder, 110, 342, font_text, navy if game["answer_input"] else gray)
    draw_text(surface, game["message"], 95, 480, font_text, green if game["message"].startswith("Benar") else red if game["message"] else white)

def draw_result(surface, game, colors, fonts):
    navy, light, gold, white, gray, green, red = colors
    font_title, font_text, font_small = fonts
    surface.fill(navy)
    draw_header(surface, draw_text, light, gold, white, font_title, font_small)
    pygame.draw.rect(surface, light, (70, 180, 960, 300), border_radius=20)
    draw_text(surface, "Level Completed!", 95, 215, font_text, gold)
    draw_text(surface, f"Score kamu: {game['score']}", 95, 270, font_text, white)

def draw_help(surface, colors, fonts):
    navy, light, gold, white, gray, green, red = colors
    font_title, font_text, font_small = fonts
    surface.fill(navy)
    draw_header(surface, draw_text, light, gold, white, font_title, font_small)
    pygame.draw.rect(surface, light, (70, 180, 960, 420), border_radius=20)
    draw_text(surface, "Cara bermain:", 95, 220, font_text, gold)
    lines = [
        "1. Pilih level.",
        "2. Baca materi singkat.",
        "3. Jawab challenge.",
        "4. Naik level dan kumpulkan skor.",
    ]
    for i, line in enumerate(lines):
        draw_text(surface, line, 95, 270 + i * 45, font_text, white)

def handle_menu_event(event, buttons):
    for button in buttons:
        button.handle(event)

def handle_levels_event(event, game, levels):
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        y = 235
        for lv in levels:
            if lv["id"] <= game["level_unlocked"] and pygame.Rect(80, y, 620, 52).collidepoint(event.pos):
                open_level(game, lv["id"])
            y += 66

def handle_material_event(event, game):
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        if pygame.Rect(820, 520, 180, 55).collidepoint(event.pos):
            set_state(game, STATE_CHALLENGE)
        if pygame.Rect(80, 520, 180, 55).collidepoint(event.pos):
            set_state(game, STATE_LEVELS)

def handle_challenge_event(event, game, levels):
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_BACKSPACE:
            game["answer_input"] = game["answer_input"][:-1]
        elif event.key == pygame.K_RETURN:
            submit_answer(game, levels)
        elif len(game["answer_input"]) < 40:
            game["answer_input"] += event.unicode

    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        if pygame.Rect(95, 400, 160, 50).collidepoint(event.pos):
            submit_answer(game, levels)
        if pygame.Rect(270, 400, 160, 50).collidepoint(event.pos):
            set_state(game, STATE_LEVELS)

def handle_result_event(event, game):
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        if pygame.Rect(95, 360, 180, 55).collidepoint(event.pos):
            set_state(game, STATE_LEVELS)
        if pygame.Rect(290, 360, 180, 55).collidepoint(event.pos):
            set_state(game, STATE_MENU)

def handle_help_event(event, game):
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        if pygame.Rect(95, 520, 180, 55).collidepoint(event.pos):
            set_state(game, STATE_MENU)

def draw_current_state(surface, game, levels, colors, fonts, buttons):
    if game["state"] == STATE_MENU:
        draw_menu(surface, game, colors, fonts)
        for button in buttons["menu"]:
            button.draw(surface)
    elif game["state"] == STATE_LEVELS:
        draw_levels(surface, game, levels, colors, fonts)
        for button in buttons["levels"]:
            button.draw(surface)
    elif game["state"] == STATE_MATERIAL:
        draw_material(surface, game, levels, colors, fonts)
        for button in buttons["material"]:
            button.draw(surface)
    elif game["state"] == STATE_CHALLENGE:
        draw_challenge(surface, game, levels, colors, fonts)
        for button in buttons["challenge"]:
            button.draw(surface)
    elif game["state"] == STATE_RESULT:
        draw_result(surface, game, colors, fonts)
        for button in buttons["result"]:
            button.draw(surface)
    elif game["state"] == STATE_HELP:
        draw_help(surface, colors, fonts)
        for button in buttons["help"]:
            button.draw(surface)
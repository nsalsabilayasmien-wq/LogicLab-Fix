import pygame

class Button:
    def __init__(self, x, y, w, h, text, action, font_text, light, gold, white):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.action = action
        self.font_text = font_text
        self.light = light
        self.gold = gold
        self.white = white

    def draw(self, surface):
        active = self.rect.collidepoint(pygame.mouse.get_pos())
        pygame.draw.rect(surface, self.gold if active else self.light, self.rect, border_radius=14)
        label = self.font_text.render(self.text, True, self.white)
        surface.blit(label, label.get_rect(center=self.rect.center))

    def handle(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.action()

def draw_text(surface, text, x, y, font, color):
    surface.blit(font.render(text, True, color), (x, y))

def draw_header(surface, draw_text_fn, light, gold, white, font_title, font_small):
    pygame.draw.rect(surface, light, (40, 30, 1020, 120), border_radius=22)
    draw_text_fn("AlgoQuest", 70, 55, font_title, gold)
    draw_text_fn("Game edukasi Python untuk belajar algoritma dan logika program", 72, 105, font_small, white)
    if event.type == pygame.MOUSEBUTTONDOWN:
    
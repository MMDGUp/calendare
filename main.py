import pygame
import sys
import math


pygame.init()
WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Календарь - 2 сентября → 3 сентября")
clock = pygame.time.Clock()


MUSIC_PATH = "shafrutinskiy.mp3"
try:
    pygame.mixer.music.load(MUSIC_PATH)
    pygame.mixer.music.play(-1)
except pygame.error:
    print(f"❌ Не удалось загрузить музыку: {MUSIC_PATH}")
    print("shafrutinskiy.mp3'")


font_date = pygame.font.SysFont('arial', 120, bold=True)
font_month = pygame.font.SysFont('arial', 60, bold=True)
font_weekday = pygame.font.SysFont('arial', 40)
font_quote = pygame.font.SysFont('arial', 30, italic=True)


flip_progress = 0.0
FLIP_DURATION = 5000
start_time = pygame.time.get_ticks()
is_flipping = False


BACKGROUND = (30, 30, 50)
CALENDAR_BG = (240, 240, 245)
CALENDAR_COVER = (200, 50, 50)
TEXT_COLOR = (40, 40, 40)
ACCENT_COLOR = (180, 40, 40)
GOLD = (218, 165, 32)


september_data = [
    {"date": "2", "weekday": "ПОНЕДЕЛЬНИК", "quote": "Я календарь переверну..."},
    {"date": "3", "weekday": "ВТОРНИК", "quote": "И снова день настал!"}
]

running = True
while running:
    current_time = pygame.time.get_ticks()


    if not is_flipping:
        elapsed = current_time - start_time
        flip_progress = min(elapsed / FLIP_DURATION, 1.0)
        if flip_progress >= 1.0:

            start_time = current_time
            flip_progress = 0.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_SPACE:

                is_flipping = True
                start_time = current_time
                flip_progress = 0.0
        elif event.type == pygame.MOUSEBUTTONDOWN:

            is_flipping = True
            start_time = current_time
            flip_progress = 0.0


    screen.fill(BACKGROUND)


    for i in range(0, WIDTH, 40):
        for j in range(0, HEIGHT, 40):
            pygame.draw.rect(screen, (35, 35, 55), (i, j, 40, 40), 1)


    calendar_rect = pygame.Rect(0, 0, 700, 500)
    calendar_rect.center = (WIDTH // 2, HEIGHT // 2 - 30)


    shadow_rect = calendar_rect.copy()
    shadow_rect.x += 15
    shadow_rect.y += 15
    pygame.draw.rect(screen, (20, 20, 20), shadow_rect, border_radius=15)


    pygame.draw.rect(screen, CALENDAR_BG, calendar_rect, border_radius=15)
    pygame.draw.rect(screen, (200, 200, 200), calendar_rect, 3, border_radius=15)


    top_rect = pygame.Rect(calendar_rect.x, calendar_rect.y, calendar_rect.width, 80)
    pygame.draw.rect(screen, CALENDAR_COVER, top_rect, border_radius=15)
    pygame.draw.rect(screen, (150, 40, 40), top_rect, 3, border_radius=15)


    clamp_rect = pygame.Rect(calendar_rect.centerx - 100, calendar_rect.y - 10, 200, 20)
    pygame.draw.rect(screen, (150, 150, 160), clamp_rect, border_radius=10)
    pygame.draw.rect(screen, (100, 100, 110), clamp_rect, 2, border_radius=10)


    pygame.draw.circle(screen, (80, 80, 90), (calendar_rect.centerx - 70, calendar_rect.y + 10), 8)
    pygame.draw.circle(screen, (80, 80, 90), (calendar_rect.centerx + 70, calendar_rect.y + 10), 8)


    month_text = font_month.render("СЕНТЯБРЬ", True, (255, 255, 255))
    screen.blit(month_text, (calendar_rect.centerx - month_text.get_width() // 2,
                             calendar_rect.y + 25))


    page_angle = flip_progress * 180
    rad_angle = math.radians(page_angle)


    current_date = september_data[0] if page_angle < 90 else september_data[1]
    next_date = september_data[1] if page_angle < 90 else september_data[0]


    page_rect = pygame.Rect(calendar_rect.x + 50, calendar_rect.y + 100,
                            calendar_rect.width - 100, calendar_rect.height - 150)


    if page_angle <= 90:

        scale_factor = math.cos(rad_angle)
        current_alpha = int(255 * (1 - page_angle / 90))
        current_scale = max(0.1, scale_factor)
    else:

        scale_factor = math.cos(math.radians(180 - page_angle))
        current_alpha = int(255 * ((page_angle - 90) / 90))
        current_scale = max(0.1, scale_factor)


    if current_scale > 0.1:

        page_surface = pygame.Surface((page_rect.width, page_rect.height), pygame.SRCALPHA)
        page_surface.fill((255, 255, 255, current_alpha))


        date_text = font_date.render(current_date["date"], True,
                                     (TEXT_COLOR[0], TEXT_COLOR[1], TEXT_COLOR[2], current_alpha))
        weekday_text = font_weekday.render(current_date["weekday"], True,
                                           (ACCENT_COLOR[0], ACCENT_COLOR[1], ACCENT_COLOR[2], current_alpha))
        quote_text = font_quote.render(current_date["quote"], True, (100, 100, 100, current_alpha))

        # Размещаем текст на странице
        page_surface.blit(date_text, (page_rect.width // 2 - date_text.get_width() // 2,
                                      page_rect.height // 3 - date_text.get_height() // 2))
        page_surface.blit(weekday_text, (page_rect.width // 2 - weekday_text.get_width() // 2,
                                         page_rect.height // 2))
        page_surface.blit(quote_text, (page_rect.width // 2 - quote_text.get_width() // 2,
                                       page_rect.height * 2 // 3))


        scaled_width = int(page_rect.width * current_scale)
        if scaled_width > 0:
            scaled_surface = pygame.transform.scale(page_surface, (scaled_width, page_rect.height))
            screen.blit(scaled_surface, (calendar_rect.centerx - scaled_width // 2, page_rect.y))


    instruction = font_quote.render("Нажмите SPACE или кликните для переворота страницы", True, GOLD)
    screen.blit(instruction, (WIDTH // 2 - instruction.get_width() // 2, HEIGHT - 50))


    if flip_progress < 1.0:
        progress_width = 300 * flip_progress
        progress_rect = pygame.Rect(WIDTH // 2 - 150, HEIGHT - 80, progress_width, 8)
        pygame.draw.rect(screen, GOLD, progress_rect, border_radius=4)
        pygame.draw.rect(screen, (100, 100, 100), (WIDTH // 2 - 150, HEIGHT - 80, 300, 8), 2, border_radius=4)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
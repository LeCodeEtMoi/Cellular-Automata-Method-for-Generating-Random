import pygame
import random
import sys
import os
import json

# ----- Initialisation -----
pygame.init()
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()
pygame.display.set_caption("Générateur procédural - Assets")

TILE_SIZE = 32
GRID_WIDTH = WIDTH // TILE_SIZE
GRID_HEIGHT = (HEIGHT - 40) // TILE_SIZE

font = pygame.font.SysFont("consolas", 24)

# ----- Couleurs -----
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 150, 255)
COLOR_WALL = (0, 0, 0)

# ----- Tuiles -----
TILE_WALL = 0
TILE_FLOOR = 1

# ----- Paramètres dynamiques -----
r1_cutoff = 5
r2_cutoff = 2
reps = 4

# ----- Chargement des assets -----
def load_assets():
    assets = {}
    folder = 'assets1'
    for tile_name in [
        'tileBlue_01', 'tileBlue_02', 'tileBlue_03', 'tileBlue_04',
        'tileBlue_05', 'tileBlue_06','tileBlue_07','tileBlue_08','tileBlue_09','tileBlue_10','tileBlue_11',
        'tileBlue_12','tileBlue_13','tileBlue_14','tileBlue_15','tileBlue_16','tileBlue_17','tileBlue_18','tileBlue_19','tileBlue_20','tileBlue_21', 
        'tileBlue_26', 'tileBlue_27'
    ]:
        path = os.path.join(folder, f"{tile_name}.png")
        if os.path.exists(path):
            assets[tile_name] = pygame.transform.scale(pygame.image.load(path).convert_alpha(), (TILE_SIZE, TILE_SIZE))
        else:
            print(f"⚠️ Asset manquant : {path}")

    # Surface pour les murs (fallback)
    wall_surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
    wall_surface.fill(COLOR_WALL)
    assets['wall'] = wall_surface
    return assets

# ----- Chargement des règles -----
def load_rules_from_json(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Rules file not found: {file_path}")
    with open(file_path, 'r') as file:
        data = json.load(file)
    for tile, rule in data.items():
        if not isinstance(rule, list):
            raise ValueError(f"Rule for {tile} must be a list of conditions.")
    return data

# ----- Génération de carte -----
def generate_map():
    grid = [[random.randint(0, 1) for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
    for _ in range(reps):
        new_grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                r1 = count_neighbors(grid, x, y, 1)
                r2 = count_neighbors(grid, x, y, 2)
                if r1 >= r1_cutoff or r2 <= r2_cutoff:
                    new_grid[y][x] = TILE_WALL
                else:
                    new_grid[y][x] = TILE_FLOOR
        grid = new_grid
    return grid

def count_neighbors(grid, x, y, radius):
    count = 0
    for dy in range(-radius, radius + 1):
        for dx in range(-radius, radius + 1):
            nx, ny = x + dx, y + dy
            if dx == 0 and dy == 0:
                continue
            if 0 <= nx < GRID_WIDTH and 0 <= ny < GRID_HEIGHT:
                count += grid[ny][nx]
            else:
                count += 1  # bord = mur
    return count

# ----- Fonctions de tuiles -----
def is_floor(grid, y, x):
    if 0 <= y < len(grid) and 0 <= x < len(grid[0]):
        return grid[y][x] == TILE_FLOOR
    return False

def get_floor_asset(grid, y, x, rules):
    voisins = {
        'up': int(is_floor(grid, y - 1, x)),
        'down': int(is_floor(grid, y + 1, x)),
        'left': int(is_floor(grid, y, x - 1)),
        'right': int(is_floor(grid, y, x + 1)),
        'diag_up_left': int(is_floor(grid, y - 1, x - 1)),
        'diag_up_right': int(is_floor(grid, y - 1, x + 1)),
        'diag_down_left': int(is_floor(grid, y + 1, x - 1)),
        'diag_down_right': int(is_floor(grid, y + 1, x + 1))
    }

    for tile_name, conditions_list in rules.items():
        for condition in conditions_list:
            if all(voisins.get(key, 0) == value for key, value in condition.items()):
                return tile_name

    return 'tileBlue_03'  # fallback visuel

# ----- Interface utilisateur -----
def draw_ui():
    pygame.draw.rect(screen, BLACK, (0, 0, WIDTH, 40))
    screen.blit(font.render(f"R1: {r1_cutoff}  (↑/↓)", True, WHITE), (10, 8))
    screen.blit(font.render(f"R2: {r2_cutoff}  (←/→)", True, WHITE), (180, 8))
    screen.blit(font.render(f"Reps: {reps}  (W/S)", True, WHITE), (350, 8))
    screen.blit(font.render("ESPACE = Générer | ÉCHAP = Quitter", True, BLUE), (550, 8))

def draw_map(grid, assets, rules):
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            if grid[y][x] == TILE_WALL:
                tile = assets['wall']
            else:
                tile_name = get_floor_asset(grid, y, x, rules)
                tile = assets.get(tile_name, assets['tileBlue_03'])
            screen.blit(tile, (x * TILE_SIZE, y * TILE_SIZE + 40))

# ----- Lancement -----
assets = load_assets()
rules = load_rules_from_json("rules.json")
grid = generate_map()

# ----- Boucle principale -----
running = True
while running:
    screen.fill(BLACK)
    draw_ui()
    draw_map(grid, assets, rules)
    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_SPACE:
                grid = generate_map()
            elif event.key == pygame.K_UP:
                r1_cutoff += 1
            elif event.key == pygame.K_DOWN:
                r1_cutoff = max(0, r1_cutoff - 1)
            elif event.key == pygame.K_RIGHT:
                r2_cutoff += 1
            elif event.key == pygame.K_LEFT:
                r2_cutoff = max(0, r2_cutoff - 1)
            elif event.key == pygame.K_w:
                reps += 1
            elif event.key == pygame.K_s:
                reps = max(0, reps - 1)

pygame.quit()
sys.exit()

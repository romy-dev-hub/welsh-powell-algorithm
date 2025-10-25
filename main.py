import pygame
import sys
import numpy as np
import random

# Initialisation Pygame
pygame.init()

# Constantes
WIDTH, HEIGHT = 1200, 800
NODE_RADIUS = 30
FONT_SIZE = 20
MAX_NODES = 20

# Couleurs
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 100, 100)
GREEN = (100, 255, 100)
BLUE = (100, 100, 255)
YELLOW = (255, 255, 100)
PURPLE = (200, 100, 255)
CYAN = (100, 255, 255)
ORANGE = (255, 165, 100)
PINK = (255, 100, 255)
LIME = (100, 255, 100)
TEAL = (100, 255, 255)
LAVENDER = (200, 100, 255)
CORAL = (255, 100, 100)
MINT = (100, 255, 200)
GOLD = (255, 215, 100)
SILVER = (200, 200, 200)
BRONZE = (205, 127, 50)

COLORS = [RED, GREEN, BLUE, YELLOW, PURPLE, CYAN, ORANGE, PINK, LIME, TEAL, 
          LAVENDER, CORAL, MINT, GOLD, SILVER, BRONZE]

class Node:
    def __init__(self, id, pos, color=WHITE):
        self.id = id
        self.pos = pos
        self.color = color
        self.color_index = None
        self.degree = 0
        self.neighbors = []

    def draw(self, screen):
        # Dessiner le cercle
        pygame.draw.circle(screen, self.color, self.pos, NODE_RADIUS)
        pygame.draw.circle(screen, BLACK, self.pos, NODE_RADIUS, 2)
        
        # Dessiner l'ID
        font = pygame.font.SysFont(None, FONT_SIZE)
        text = font.render(str(self.id), True, BLACK)
        text_rect = text.get_rect(center=self.pos)
        screen.blit(text, text_rect)
        
        # Afficher la couleur si assignée
        if self.color_index is not None:
            color_font = pygame.font.SysFont(None, 16)
            color_text = color_font.render(f"C{self.color_index + 1}", True, BLACK)
            color_rect = color_text.get_rect(center=(self.pos[0], self.pos[1] + 15))
            screen.blit(color_text, color_rect)

class GraphColoring:
    def __init__(self):
        self.nodes = {}
        self.edges = []
        self.num_nodes = 0
        self.generated = False
        self.colored = False
        self.color_groups = []
        
    def generate_random_graph(self, n):
        """Génère un graphe aléatoire avec n sommets"""
        self.num_nodes = min(n, MAX_NODES)
        self.nodes = {}
        self.edges = []
        self.generated = True
        self.colored = False
        self.color_groups = []
        
        # Générer des positions en cercle pour une meilleure visualisation
        center_x, center_y = WIDTH // 2, HEIGHT // 2
        radius = min(WIDTH, HEIGHT) // 3
        
        for i in range(self.num_nodes):
            angle = 2 * np.pi * i / self.num_nodes
            x = center_x + radius * np.cos(angle)
            y = center_y + radius * np.sin(angle)
            self.nodes[i] = Node(i, (int(x), int(y)))
        
        # Générer des arêtes aléatoires (environ 1.5 * n arêtes)
        max_edges = min(self.num_nodes * (self.num_nodes - 1) // 2, int(1.5 * self.num_nodes))
        edges_generated = 0
        
        while edges_generated < max_edges:
            u = random.randint(0, self.num_nodes - 1)
            v = random.randint(0, self.num_nodes - 1)
            
            if u != v and (u, v) not in self.edges and (v, u) not in self.edges:
                self.edges.append((u, v))
                self.nodes[u].neighbors.append(v)
                self.nodes[v].neighbors.append(u)
                self.nodes[u].degree += 1
                self.nodes[v].degree += 1
                edges_generated += 1
    
    def welsh_powell_coloring(self):
        """Algorithme de Welsh-Powell pour la coloration"""
        if not self.generated:
            return 0
            
        # Trier les sommets par degré décroissant
        sorted_nodes = sorted(self.nodes.values(), key=lambda x: x.degree, reverse=True)
        
        # Réinitialiser les couleurs
        for node in self.nodes.values():
            node.color = WHITE
            node.color_index = None
        
        # Coloration
        color_index = 0
        colored_count = 0
        self.color_groups = []
        
        while colored_count < self.num_nodes:
            current_color_group = []
            
            # Essayer de colorier avec la couleur actuelle
            for node in sorted_nodes:
                if node.color_index is None:
                    # Vérifier si adjacent à un sommet déjà colorié avec cette couleur
                    can_color = True
                    for neighbor_id in node.neighbors:
                        neighbor = self.nodes[neighbor_id]
                        if neighbor.color_index == color_index:
                            can_color = False
                            break
                    
                    if can_color:
                        node.color = COLORS[color_index % len(COLORS)]
                        node.color_index = color_index
                        current_color_group.append(node.id)
                        colored_count += 1
            
            self.color_groups.append(current_color_group)
            color_index += 1
        
        self.colored = True
        return color_index
    
    def draw(self, screen):
        screen.fill(WHITE)
        
        if not self.generated:
            self.draw_landing_page(screen)
            return
        
        # Dessiner les arêtes
        for edge in self.edges:
            start_pos = self.nodes[edge[0]].pos
            end_pos = self.nodes[edge[1]].pos
            pygame.draw.line(screen, (150, 150, 150), start_pos, end_pos, 1)
        
        # Dessiner les sommets
        for node in self.nodes.values():
            node.draw(screen)
        
        # Afficher les informations
        self.draw_info(screen)
    
    def draw_landing_page(self, screen):
        """Page d'accueil avec instructions claires"""
        font_large = pygame.font.SysFont(None, 48)
        font_medium = pygame.font.SysFont(None, 36)
        font_small = pygame.font.SysFont(None, 24)
        
        # Titre principal
        title = font_large.render("Générateur de Coloration de Graphes", True, BLACK)
        title_rect = title.get_rect(center=(WIDTH//2, 100))
        screen.blit(title, title_rect)
        
        # Sous-titre
        subtitle = font_medium.render("Algorithme de Welsh-Powell", True, BLUE)
        subtitle_rect = subtitle.get_rect(center=(WIDTH//2, 150))
        screen.blit(subtitle, subtitle_rect)
        
        # Instructions principales
        instructions = [
            "COMMENT JOUER :",
            "1. Entrez le nombre de sommets (1-20)",
            "2. Appuyez sur ENTRÉE pour générer le graphe",
            "3. Appuyez sur ESPACE pour appliquer la coloration",
            "4. Appuyez sur R pour réinitialiser"
        ]
        
        for i, line in enumerate(instructions):
            color = BLUE if i == 0 else BLACK
            text = font_medium.render(line, True, color)
            screen.blit(text, (WIDTH//2 - 250, 220 + i * 40))
        
        # Zone de saisie
        input_bg = pygame.Rect(WIDTH//2 - 150, 450, 300, 60)
        pygame.draw.rect(screen, (240, 240, 240), input_bg)
        pygame.draw.rect(screen, BLACK, input_bg, 2)
        
        input_label = font_medium.render("Nombre de sommets:", True, BLACK)
        input_label_rect = input_label.get_rect(center=(WIDTH//2, 420))
        screen.blit(input_label, input_label_rect)
        
        # Tips supplémentaires
        tips = [
            "💡 Utilisez les touches numériques (0-9) pour saisir",
            "💡 Appuyez sur ENTREE pour valider",
            "💡 Maximum 20 sommets pour une bonne visualisation"
        ]
        
        for i, tip in enumerate(tips):
            text = font_small.render(tip, True, (100, 100, 100))
            screen.blit(text, (WIDTH//2 - 200, 550 + i * 25))
    
    def draw_info(self, screen):
        font = pygame.font.SysFont(None, 36)
        small_font = pygame.font.SysFont(None, 24)
        
        # Informations générales
        info_text = f"Graphe: {self.num_nodes} sommets, {len(self.edges)} arêtes"
        info_surface = font.render(info_text, True, BLACK)
        screen.blit(info_surface, (20, 20))
        
        if self.colored:
            # Résultats de coloration
            num_colors = len(self.color_groups)
            result_text = f"Nombre chromatique: {num_colors} couleurs"
            result_surface = font.render(result_text, True, BLACK)
            screen.blit(result_surface, (20, 60))
            
            # Afficher les groupes de couleurs
            y_pos = 100
            for i, group in enumerate(self.color_groups):
                color_demo = pygame.Rect(20, y_pos, 20, 20)
                pygame.draw.rect(screen, COLORS[i % len(COLORS)], color_demo)
                pygame.draw.rect(screen, BLACK, color_demo, 1)
                
                group_text = f"Couleur {i+1}: {group}"
                group_surface = small_font.render(group_text, True, BLACK)
                screen.blit(group_surface, (50, y_pos))
                y_pos += 25
        
        # Instructions pendant le jeu
        instructions = [
            "ESPACE: Appliquer la coloration",
            "R: Nouveau graphe",
            "Nouveau nombre: 0-9"
        ]
        
        for i, instr in enumerate(instructions):
            instr_surface = small_font.render(instr, True, BLACK)
            screen.blit(instr_surface, (WIDTH - 250, 20 + i * 25))

def main():
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Coloration de Graphes - Algorithme de Welsh-Powell")
    clock = pygame.time.Clock()
    
    graph = GraphColoring()
    current_input = ""
    input_active = True
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            elif event.type == pygame.KEYDOWN:
                if input_active:
                    # Saisie du nombre de sommets
                    if event.key == pygame.K_RETURN and current_input:
                        n = int(current_input)
                        if 1 <= n <= MAX_NODES:
                            graph.generate_random_graph(n)
                            input_active = False
                        current_input = ""
                    
                    elif event.key == pygame.K_BACKSPACE:
                        current_input = current_input[:-1]
                    
                    elif event.unicode.isdigit():
                        if len(current_input) < 2:  # Max 2 chiffres
                            current_input += event.unicode
                
                else:
                    # Commandes après génération du graphe
                    if event.key == pygame.K_SPACE and graph.generated:
                        num_colors = graph.welsh_powell_coloring()
                        print(f"Coloration appliquée! {num_colors} couleurs utilisées.")
                    
                    elif event.key == pygame.K_r:
                        graph = GraphColoring()
                        current_input = ""
                        input_active = True
                    
                    elif event.unicode.isdigit():
                        # Permettre de changer le nombre sans réinitialiser complètement
                        current_input = event.unicode
                        input_active = True
        
        # Dessiner
        graph.draw(screen)
        
        # Afficher la saisie en cours (uniquement sur la page d'accueil)
        if input_active and not graph.generated:
            font = pygame.font.SysFont(None, 48)
            input_display = font.render(current_input if current_input else "_", True, BLUE)
            input_rect = input_display.get_rect(center=(WIDTH//2, 480))
            screen.blit(input_display, input_rect)
            
            # Message d'attente
            if not current_input:
                prompt = pygame.font.SysFont(None, 24).render("Tapez un nombre...", True, (150, 150, 150))
                prompt_rect = prompt.get_rect(center=(WIDTH//2, 510))
                screen.blit(prompt, prompt_rect)
        
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
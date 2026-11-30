import pygame

def display(nodes):
    pygame.init()
    pygame.display.set_caption("DASGO MCO2 DISPLAY")
    screen_size = (800, 600)
    screen = pygame.display.set_mode(screen_size)

    gap = (50, 50)
    radius = 15
    offset = (screen_size[0] / 2 + radius - (gap[0] * 8) / 2, 25)

    running = True
    while running:
        screen.fill((30, 30, 60))

        for node in nodes:
            for connection in node.connected:
                start_pos = (node.x * gap[0] + offset[0], node.y * gap[1] + offset[1])
                target_node = nodes[connection]
                end_pos = (target_node.x * gap[0] + offset[0], target_node.y * gap[1] + offset[1])
                pygame.draw.line(screen, "white", start_pos, end_pos, 5)

        for node in nodes:
            color = (0, 0, 0)
            if node.type == "Treasure":
                color = "gold1"
            elif node.type == "Enemy":
                color = "firebrick1"
            elif node.type == "Mystery":
                color = "indigo"
            elif node.type == "Rest":
                color = "grey"
            elif node.type == "Merchant":
                color = "chartreuse2"
            pos = (node.x * gap[0] + offset[0], node.y * gap[1] + offset[1])
            pygame.draw.circle(screen, color, pos, radius)

            font = pygame.font.SysFont(None, 30)
            text_surface = font.render(str(node.ID), True, "white")

            text_rect = text_surface.get_rect(center=pos)
            screen.blit(text_surface, text_rect)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
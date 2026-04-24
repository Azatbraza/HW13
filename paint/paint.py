import pygame

def main():
    pygame.init()
    screen = pygame.display.set_mode((640, 480))
    clock = pygame.time.Clock()
    
    # --- State Variables ---
    radius = 15
    drawing = False
    current_tool = 'pen' # options: 'pen', 'rectangle', 'circle', 'eraser'
    color_mode = (0, 0, 255) # Default Blue
    
    # List to store everything we draw: [type, color, position, radius/size]
    objects = [] 

    while True:
        screen.fill((0, 0, 0)) # Clear screen
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
            if event.type == pygame.KEYDOWN:
                # Color Selection
                if event.key == pygame.K_r: color_mode = (255, 0, 0)
                elif event.key == pygame.K_g: color_mode = (0, 255, 0)
                elif event.key == pygame.K_b: color_mode = (0, 0, 255)
                
                # Tool Selection
                elif event.key == pygame.K_s: current_tool = 'rectangle'
                elif event.key == pygame.K_c: current_tool = 'circle'
                elif event.key == pygame.K_p: current_tool = 'pen'
                elif event.key == pygame.K_e: current_tool = 'eraser'
                
                # Exit
                elif event.key == pygame.K_ESCAPE: return

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: drawing = True
                # Change size with scroll wheel or specific buttons
                if event.button == 4: radius = min(100, radius + 1)
                if event.button == 5: radius = max(1, radius - 1)

            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1: drawing = False

            if event.type == pygame.MOUSEMOTION:
                if drawing:
                    pos = event.pos
                    # Eraser is just a black pen
                    active_color = (0, 0, 0) if current_tool == 'eraser' else color_mode
                    
                    # Add new drawing instruction to our list
                    objects.append([current_tool, active_color, pos, radius])

        # --- Draw all stored objects ---
        for obj in objects:
            tool_type, color, pos, size = obj
            
            if tool_type == 'pen' or tool_type == 'eraser':
                pygame.draw.circle(screen, color, pos, size)
            elif tool_type == 'rectangle':
                # Draws a square centered at mouse
                pygame.draw.rect(screen, color, (pos[0]-size, pos[1]-size, size*2, size*2))
            elif tool_type == 'circle':
                pygame.draw.circle(screen, color, pos, size, 2) # Outline circle

        # Simple UI Text
        font = pygame.font.SysFont("Arial", 18)
        instructions = font.render(f"Tool: {current_tool} | Color: {color_mode} | Size: {radius}", True, (255, 255, 255))
        screen.blit(instructions, (10, 10))

        pygame.display.flip()
        clock.tick(60)

if __name__ == '__main__':
    main()
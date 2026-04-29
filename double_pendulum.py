import pygame
import math

pygame.init()
font = pygame.font.SysFont(None, 30)
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Constants
g = 9.81
L1 = 200
L2 = 200
m1 = 20
m2 = 20

theta1 = math.pi / 2
theta2 = math.pi / 2
omega1 = 0
omega2 = 0
theta1_b = math.pi / 2 + 0.01
theta2_b = math.pi / 2
omega1_b = 0
omega2_b = 0
origin = (WIDTH // 2, HEIGHT // 4)

trail = []
trail_b = []
energy_history = []

running = True
dt = 0.05

while running:
    clock.tick(60)
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Equations of motion
    num1 = -g * (2 * m1 + m2) * math.sin(theta1)
    num2 = -m2 * g * math.sin(theta1 - 2 * theta2)
    num3 = -2 * math.sin(theta1 - theta2) * m2
    num4 = omega2**2 * L2 + omega1**2 * L1 * math.cos(theta1 - theta2)
    den = L1 * (2 * m1 + m2 - m2 * math.cos(2 * theta1 - 2 * theta2))
    a1 = (num1 + num2 + num3 * num4) / den

    num1 = 2 * math.sin(theta1 - theta2)
    num2 = omega1**2 * L1 * (m1 + m2)
    num3 = g * (m1 + m2) * math.cos(theta1)
    num4 = omega2**2 * L2 * m2 * math.cos(theta1 - theta2)
    den = L2 * (2 * m1 + m2 - m2 * math.cos(2 * theta1 - 2 * theta2))
    a2 = (num1 * (num2 + num3 + num4)) / den

    omega1 += a1 * dt
    omega2 += a2 * dt
    theta1 += omega1 * dt
    theta2 += omega2 * dt
    # -------- SECOND PENDULUM (CHAOS DEMO) --------

    num1_b = -g * (2 * m1 + m2) * math.sin(theta1_b)
    num2_b = -m2 * g * math.sin(theta1_b - 2 * theta2_b)
    num3_b = -2 * math.sin(theta1_b - theta2_b) * m2
    num4_b = omega2_b**2 * L2 + omega1_b**2 * L1 * math.cos(theta1_b - theta2_b)
    den_b = L1 * (2 * m1 + m2 - m2 * math.cos(2 * theta1_b - 2 * theta2_b))
    a1_b = (num1_b + num2_b + num3_b * num4_b) / den_b

    num1_b = 2 * math.sin(theta1_b - theta2_b)
    num2_b = omega1_b**2 * L1 * (m1 + m2)
    num3_b = g * (m1 + m2) * math.cos(theta1_b)
    num4_b = omega2_b**2 * L2 * m2 * math.cos(theta1_b - theta2_b)
    den_b = L2 * (2 * m1 + m2 - m2 * math.cos(2 * theta1_b - 2 * theta2_b))
    a2_b = (num1_b * (num2_b + num3_b + num4_b)) / den_b

    omega1_b += a1_b * dt
    omega2_b += a2_b * dt
    theta1_b += omega1_b * dt
    theta2_b += omega2_b * dt 
    
    diff = abs(theta1 - theta1_b)

    # ---- ENERGY CALCULATION ----

    v1 = L1 * omega1

    v2 = math.sqrt(
        (L1 * omega1)**2 +
        (L2 * omega2)**2 +
        2 * L1 * L2 * omega1 * omega2 * math.cos(theta1 - theta2)
    )

    h1 = L1 * (1 - math.cos(theta1))
    h2 = h1 + L2 * (1 - math.cos(theta2))

    KE = 0.5 * m1 * v1**2 + 0.5 * m2 * v2**2
    PE = m1 * g * h1 + m2 * g * h2
    E_total = KE + PE
    energy_history.append(E_total)

    if len(energy_history) > 300:
        energy_history.pop(0)

    x1 = origin[0] + L1 * math.sin(theta1)
    y1 = origin[1] + L1 * math.cos(theta1)

    x2 = x1 + L2 * math.sin(theta2)
    y2 = y1 + L2 * math.cos(theta2)

    x1b = origin[0] + L1 * math.sin(theta1_b)
    y1b = origin[1] + L1 * math.cos(theta1_b)

    x2b = x1b + L2 * math.sin(theta2_b)
    y2b = y1b + L2 * math.cos(theta2_b)
    trail.append((x2, y2))
    trail_b.append((x2b, y2b))
    if len(trail) > 1000:
        trail.pop(0)

    if len(trail_b) > 1000:
        trail_b.pop(0)

    for point in trail:
        pygame.draw.circle(screen, (255, 0, 0), (int(point[0]), int(point[1])), 2)
    for point in trail_b:
        pygame.draw.circle(screen, (0, 255, 255), (int(point[0]), int(point[1])), 2)
    pygame.draw.line(screen, (255, 255, 255), origin, (x1, y1), 2)
    pygame.draw.line(screen, (255, 255, 255), (x1, y1), (x2, y2), 2)

    pygame.draw.circle(screen, (255, 0, 0), (int(x1), int(y1)), m1 // 2)
    pygame.draw.circle(screen, (0, 0, 255), (int(x2), int(y2)), m2 // 2)
    
    pygame.draw.line(screen, (255, 255, 0), origin, (x1b, y1b), 2)
    pygame.draw.line(screen, (255, 255, 0), (x1b, y1b), (x2b, y2b), 2)

    pygame.draw.circle(screen, (255, 165, 0), (int(x1b), int(y1b)), m1 // 2)
    pygame.draw.circle(screen, (0, 255, 0), (int(x2b), int(y2b)), m2 // 2)
    font = pygame.font.SysFont("Arial", 20)
    energy_text = font.render(f"Total Energy: {E_total:.2f}", True, (255,255,255))
    screen.blit(energy_text, (20, 20))


    # ---- ENERGY GRAPH ----
    graph_x = 500
    graph_y = 50
    graph_width = 250
    graph_height = 150

    pygame.draw.rect(screen, (50, 50, 50), (graph_x, graph_y, graph_width, graph_height))

    if len(energy_history) > 1:
        max_energy = max(energy_history)
        min_energy = min(energy_history)
        energy_range = max_energy - min_energy if max_energy != min_energy else 1

        for i in range(len(energy_history)-1):
            x1 = graph_x + i
            y1 = graph_y + graph_height - int((energy_history[i] - min_energy) / energy_range * graph_height)
            x2 = graph_x + i + 1
            y2 = graph_y + graph_height - int((energy_history[i+1] - min_energy) / energy_range * graph_height)

            pygame.draw.line(screen, (0,255,0), (x1,y1), (x2,y2), 2)
    text = font.render(f"Angle Difference: {diff:.4f}", True, (255, 255, 255))
    screen.blit(text, (20, 55))

    pygame.display.flip()

pygame.quit()
import numpy as np

GRAVITATIONAL_CONSTANT = 6.674e-11

class Body:
    def __init__(self, name, color, mass, radius, x, y, vx, vy):
        self.name = name
        self.color = color
        self.mass = mass
        self.radius = radius
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy

    def compute_acceleration(self, bodies):
        ax, ay = 0, 0
        for body in bodies:
            if body is self:
                continue

            dx = body.x - self.x
            dy = body.y - self.y

            r = np.sqrt(dx**2 + dy**2)

            if r < body.radius:
                print(f"Collision detected between {self.name} and {body.name}")
                continue

            a = GRAVITATIONAL_CONSTANT * body.mass / r**3
            ax += a * dx
            ay += a * dy
        return ax, ay

def simulate(bodies, steps, dt):
    trajectories = {body: ([], []) for body in bodies}

    for _ in range(int(steps)):
        accelerations = {body: body.compute_acceleration(bodies) for body in bodies}

        for body in bodies:
            ax, ay = accelerations[body]
            old_vx, old_vy = body.vx, body.vy
            body.vx += ax * dt
            body.vy += ay * dt
            body.x += old_vx * dt + 0.5 * ax * dt**2
            body.y += old_vy * dt + 0.5 * ay * dt**2
            trajectories[body][0].append(body.x)
            trajectories[body][1].append(body.y)

    return trajectories
import matplotlib.pyplot as plt
import matplotlib.animation as animation

from body import *

AU = 1.496e11

EARTH_MASS = 5.972e24
EARTH_RADIUS = 6.4e6

MOON_MASS = 7.346e22
MOON_RADIUS = 1.74e6

SUN_MASS = 1.989e30
SUN_RADIUS = 6.98e8

sun = Body("Sun", "yellow", SUN_MASS, SUN_RADIUS, 0, 0, 0, 0)
earth = Body("Earth", "blue", EARTH_MASS, EARTH_RADIUS, AU, 0, 0, 29780)
moon = Body("Luna", "grey", MOON_MASS, MOON_RADIUS, AU + 3.84e8, 0, 0, 29780 + 1022)

bodies = [sun, earth, moon]
trajectories = simulate(bodies, steps=3.156e5, dt=100)

traj = {body: (list(x), list(y)) for body, (x, y) in trajectories.items()}

plt.style.use('dark_background')
fig, ax = plt.subplots(figsize=(6,6))
ax.set_aspect('equal')
ax.set_facecolor('black')

lines = {body: ax.plot([], [], color=body.color, linewidth=0.5)[0] for body in bodies}
circles = {body: plt.Circle((0, 0), body.radius, color=body.color) for body in bodies}

for circle in circles.values():
    ax.add_patch(circle)

limit = 1.6 * AU
ax.set_xlim(-limit, limit)
ax.set_ylim(-limit, limit)

SPEED = 50
TRAIL_LENGTH = 1000 * SPEED

def update(frame):
    real_frame = min(frame * SPEED, len(traj[sun][0]) - 1)
    for body in bodies:
        x_pos, y_pos = traj[body]

        start = max(0, real_frame - TRAIL_LENGTH)
        lines[body].set_data(x_pos[start:real_frame], y_pos[start:real_frame])

        circles[body].center = (x_pos[real_frame], y_pos[real_frame])

    return list(lines.values()) + list(circles.values())

frames = len(traj[sun][0]) // SPEED
ani = animation.FuncAnimation(fig, update, frames=frames, interval=20, blit=True)

plt.legend(handles=[circles[b] for b in bodies], labels=[b.name for b in bodies], loc='upper left')
plt.show()

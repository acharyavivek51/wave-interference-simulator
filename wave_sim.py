import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

plt.style.use('dark_background')

time = np.linspace(0, 1, 500)

fig, ax = plt.subplots()

ax.set_xlim(0, 1)
ax.set_ylim(-3, 3)
ax.grid(True)

paused = False
history = []
pulses = []

class Pulse:
    def __init__(self, wave_type, position, direction):
        self.wave_type = wave_type
        self.position = position
        self.direction = direction
        self.velocity = 0.005

    def update(self):
        self.position += self.velocity * self.direction

        # Reflect from boundaries
        if self.position > 0.9 or self.position < 0.1:
            self.direction *= -1

    def generate(self):
        wave = np.zeros_like(time)

        region = (
            (time > self.position - 0.05) &
            (time < self.position + 0.05)
        )

        t = time[region]

        if self.wave_type == "square":
            wave[region] = 1

        elif self.wave_type == "sine":
            wave[region] = np.sin(
                2 * np.pi * (t - self.position) / 0.1
            )

        elif self.wave_type == "gaussian":
            wave[region] = np.exp(
                -((t - self.position) ** 2) / 0.0005
            )

        elif self.wave_type == "triangle":
            wave[region] = (
                1 - np.abs((t - self.position) / 0.05)
            )

        elif self.wave_type == "saw":
            wave[region] = (
                1 - 2 * (t - (self.position - 0.05)) / 0.1
            )

        return wave

line, = ax.plot([], [], color='lime', linewidth=2)

def animate(frame):

    if paused:
        return [line]

    combined = np.zeros_like(time)

    for pulse in pulses:
        pulse.update()
        combined += pulse.generate()

    history.append(combined.copy())

    if len(history) > 15:
        history.pop(0)

    trail = np.nanmean(history, axis=0)

    line.set_data(time, trail)

    return [line]

def on_key(event):
    global paused

    if event.key == ' ':
        paused = not paused

    elif event.key == 'r':
        pulses.clear()
        history.clear()

    elif event.key == '1':
        pulses.append(Pulse("square", 0.2, 1))

    elif event.key == '2':
        pulses.append(Pulse("sine", 0.2, 1))

    elif event.key == '3':
        pulses.append(Pulse("gaussian", 0.2, 1))

    elif event.key == '4':
        pulses.append(Pulse("triangle", 0.2, 1))

    elif event.key == '5':
        pulses.append(Pulse("saw", 0.8, -1))

fig.canvas.mpl_connect('key_press_event', on_key)

ani = FuncAnimation(
    fig,
    animate,
    interval=30,
    blit=True,
    cache_frame_data=False
)

plt.show()
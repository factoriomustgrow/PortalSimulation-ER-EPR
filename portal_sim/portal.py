import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Сетка 60x60 связанных спинов (3600 димеров 13C)
N = 60
phases = np.random.uniform(0, 2 * np.pi, (N, N))
natural_freq = np.random.normal(0.0, 0.15, (N, N))

# Сила связи между соседними атомами в решётке алмаза
K_coupling = 0.28
# Частота внешней накачки темпорального кристалла (попробуй менять от 0.05 до 0.4)
pump_freq = 0.18

fig, ax = plt.subplots(figsize=(6.5, 6.5))
img = ax.imshow(np.sin(phases), cmap='twilight_shifted', vmin=-1, vmax=1)
ax.set_title("Эмерджентная синхронизация 3600 димеров ¹³C\n(Формирование резонансного моста между панелями)")
ax.axis('off')

# Рисуем контуры двух портальных панелей (слева и справа)
rect_a = plt.Rectangle((8, 18), 10, 24, linewidth=2.5, edgecolor='#00a8ff', facecolor='none')
rect_b = plt.Rectangle((42, 18), 10, 24, linewidth=2.5, edgecolor='#ff9f43', facecolor='none')
ax.add_patch(rect_a)
ax.add_patch(rect_b)

def update(frame):
    global phases
    # Взаимодействие каждого спина с 4 ближайшими соседями (модель Курамото)
    up    = np.roll(phases, -1, axis=0)
    down  = np.roll(phases,  1, axis=0)
    left  = np.roll(phases, -1, axis=1)
    right = np.roll(phases,  1, axis=1)

    interaction = (np.sin(up - phases) + np.sin(down - phases) +
                   np.sin(left - phases) + np.sin(right - phases))

    # Накачка только в зонах двух портальных панелей (синей и оранжевой)
    pump = np.zeros((N, N))
    pump[18:42, 8:18]  = pump_freq * np.sin(frame * 0.2)
    pump[18:42, 42:52] = pump_freq * np.sin(frame * 0.2)

    phases += natural_freq + K_coupling * interaction + pump
    img.set_data(np.sin(phases))
    return [img]

ani = FuncAnimation(fig, update, frames=400, interval=30, blit=True)
plt.show()

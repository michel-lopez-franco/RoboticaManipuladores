

#!/usr/bin/env python3
"""
Animación de rotación de un sistema de ejes y proyecciones de un punto P.
Muestra:
 - Ejes fijos (x, y)
 - Ejes rotados (x', y') girando con ángulo alpha
 - Punto P fijo en el mundo
 - Proyecciones de P en ambos sistemas (p_x, p_y) y (p'_x, p'_y)

Ejecutar: python3 02_rotacion_anim.py

Si no hay DISPLAY (entornos headless) intentará guardar la animación en 'rotacion.gif'.
"""
import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation

# Configuración del punto P en coordenadas del marco fijo (mundo)
P = np.array([1.2, 0.8])  # puede ajustar

# Tamaño de ejes para mostrar
L = 2.0

fig, ax = plt.subplots(figsize=(6,6))
ax.set_aspect('equal')
ax.set_xlim(-L, L)
ax.set_ylim(-L, L)
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_title("Rotación de ejes y proyecciones (animación)")

# Dibujar ejes fijos (world)
ax.plot([-L, L], [0,0], color='k', linewidth=1)  # eje x
ax.plot([0,0], [-L, L], color='k', linewidth=1)  # eje y
ax.arrow(0,0,0.9*L,0, head_width=0.06, head_length=0.08, fc='k', ec='k')
ax.arrow(0,0,0,0.9*L, head_width=0.06, head_length=0.08, fc='k', ec='k')
ax.text(L*0.92, -0.06, "x", fontsize=12)
ax.text(-0.06, L*0.92, "y", fontsize=12)

# Punto P fijo
pt_P, = ax.plot([P[0]], [P[1]], 'ko')
text_P = ax.text(P[0]+0.05, P[1]+0.05, 'P', fontsize=12)

# Elementos animados: ejes rotados, proyecciones y textos
line_xprime, = ax.plot([], [], color='tab:blue', lw=2, label="x'")
line_yprime, = ax.plot([], [], color='tab:orange', lw=2, label="y'")

# Proyecciones (punto proyectado sobre eje x fijo y sobre eje x')
proj_x_world, = ax.plot([], [], 'k--', linewidth=1)
proj_y_world, = ax.plot([], [], 'k--', linewidth=1)
proj_xprime, = ax.plot([], [], 'b--', linewidth=1)
proj_yprime, = ax.plot([], [], 'orange', linestyle='--', linewidth=1)

# Puntos de intersección
pt_px_world, = ax.plot([], [], 'ks', markersize=4)
pt_py_world, = ax.plot([], [], 'ks', markersize=4)
pt_pxprime, = ax.plot([], [], 'bs', markersize=6)
pt_pyprime, = ax.plot([], [], 'o', color='orange', markersize=6)

# Textos con coordenadas
txt_world = ax.text(-L*0.95, L*0.88, '', fontsize=10)
txt_prime = ax.text(-L*0.95, L*0.76, '', fontsize=10)
angle_text = ax.text(-L*0.95, L*0.64, '', fontsize=10)

ax.legend(loc='upper right')

# Preparar funciones auxiliares

def rotation_matrix(alpha):
    c = np.cos(alpha)
    s = np.sin(alpha)
    return np.array([[c, -s],[s, c]])


def init():
    line_xprime.set_data([], [])
    line_yprime.set_data([], [])
    proj_x_world.set_data([], [])
    proj_y_world.set_data([], [])
    proj_xprime.set_data([], [])
    proj_yprime.set_data([], [])
    pt_px_world.set_data([], [])
    pt_py_world.set_data([], [])
    pt_pxprime.set_data([], [])
    pt_pyprime.set_data([], [])
    txt_world.set_text('')
    txt_prime.set_text('')
    angle_text.set_text('')
    return (line_xprime, line_yprime, proj_x_world, proj_y_world,
            proj_xprime, proj_yprime, pt_px_world, pt_py_world,
            pt_pxprime, pt_pyprime, txt_world, txt_prime, angle_text)


def animate(i):
    # ángulo en radianes (rotando continuamente)
    alpha = np.deg2rad(i % 360)

    R = rotation_matrix(alpha)
    # direcciones de los ejes rotados en coordenadas del mundo
    xprime_dir = R @ np.array([1.0, 0.0])  # [cos, sin]
    yprime_dir = R @ np.array([0.0, 1.0])  # [-sin, cos]

    # Dibujar ejes rotados (desde origen hasta L * dir)
    line_xprime.set_data([0, L*xprime_dir[0]], [0, L*xprime_dir[1]])
    line_yprime.set_data([0, L*yprime_dir[0]], [0, L*yprime_dir[1]])

    # Proyecciones en ejes del mundo
    px_world = np.array([P[0], 0.0])
    py_world = np.array([0.0, P[1]])
    proj_x_world.set_data([P[0], P[0]], [P[1], 0.0])  # vertical dashed
    proj_y_world.set_data([P[0], 0.0], [P[1], P[1]])  # horizontal dashed
    pt_px_world.set_data([px_world[0]], [px_world[1]])
    pt_py_world.set_data([py_world[0]], [py_world[1]])

    # Proyección de P sobre el eje x' y y' (en mundo coords)
    dot_xp = np.dot(P, xprime_dir)  # p'_x (escala)
    dot_yp = np.dot(P, yprime_dir)  # p'_y
    proj_on_xp = dot_xp * xprime_dir
    proj_on_yp = dot_yp * yprime_dir

    # Dibujar líneas desde P a la proyección sobre x' y sobre y'
    proj_xprime.set_data([P[0], proj_on_xp[0]], [P[1], proj_on_xp[1]])
    proj_yprime.set_data([P[0], proj_on_yp[0]], [P[1], proj_on_yp[1]])
    pt_pxprime.set_data([proj_on_xp[0]], [proj_on_xp[1]])
    pt_pyprime.set_data([proj_on_yp[0]], [proj_on_yp[1]])

    # Actualizar textos con valores numéricos
    txt_world.set_text(f"(p_x, p_y) = ({P[0]:.2f}, {P[1]:.2f})")
    txt_prime.set_text(f"(p'_x, p'_y) = ({dot_xp:.2f}, {dot_yp:.2f})")
    angle_text.set_text(f"alpha = {np.rad2deg(alpha):.1f}°")

    return (line_xprime, line_yprime, proj_x_world, proj_y_world,
            proj_xprime, proj_yprime, pt_px_world, pt_py_world,
            pt_pxprime, pt_pyprime, txt_world, txt_prime, angle_text)

# Crear animación
frames = 35#360
ani = animation.FuncAnimation(fig, animate, frames=frames, init_func=init,
                              interval=60, blit=False)

# Si no hay DISPLAY guardamos la animación como gif, si es posible
if os.environ.get('DISPLAY', '') == '':
    print('No se detecta DISPLAY. Intentando guardar animación en rotacion.gif (puede tardar).')
    try:
        from matplotlib.animation import PillowWriter
        writer = PillowWriter(fps=30)
        ani.save('rotacion.gif', writer=writer)
        print("Guardado: rotacion.gif")
    except Exception as e:
        print('Error guardando GIF:', e)
        print('La animación funciona en entornos con DISPLAY; para verla localmente ejecute este script en su máquina con GUI.')
else:
    plt.show()

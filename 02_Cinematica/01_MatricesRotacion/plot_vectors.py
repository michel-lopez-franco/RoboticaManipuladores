import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, FancyArrowPatch

# Coordenadas de los vectores (ajusta si quieres otros valores)
p = np.array([2.0, 3.5])
p2 = np.array([3.2, 2.0])

# Preparar figura
fig, ax = plt.subplots(figsize=(6,6))
ax.set_aspect('equal')

# Límites con un poco de margen
xmax = max(p[0], p2[0]) + 1.0
ymax = max(p[1], p2[1]) + 1.0
ax.set_xlim(-0.5, xmax)
ax.set_ylim(-0.5, ymax)

# Ejes con flechas
ax.annotate('', xy=(xmax, 0), xytext=(0, 0), arrowprops=dict(arrowstyle='->', linewidth=1.2, color='k'))
ax.annotate('', xy=(0, ymax), xytext=(0, 0), arrowprops=dict(arrowstyle='->', linewidth=1.2, color='k'))

# Origen marcado con un círculo y etiqueta 'z'
origin_circle = Circle((0,0), 0.08, facecolor='white', edgecolor='k', linewidth=1.2, zorder=5)
ax.add_patch(origin_circle)
ax.text(-0.2, -0.12, 'z', fontsize=12, ha='center', va='center')

# Dibujar vectores p y p' como flechas
arr1 = FancyArrowPatch((0,0), (p[0], p[1]), arrowstyle='->', mutation_scale=18,
                       linewidth=2, color='black')
arr2 = FancyArrowPatch((0,0), (p2[0], p2[1]), arrowstyle='->', mutation_scale=18,
                       linewidth=2, color='black')
ax.add_patch(arr1)
ax.add_patch(arr2)

# Etiquetas cerca de las puntas
ax.text(p[0]*0.92, p[1]*0.92, 'p', fontsize=14, ha='right', va='bottom')
ax.text(p2[0]*0.98, p2[1]*0.98, "p'", fontsize=14, ha='left', va='bottom')

# Líneas punteadas mostrando proyecciones a ejes
ax.plot([p[0], p[0]], [0, p[1]], linestyle='--', color='gray')
ax.plot([0, p[0]], [p[1], p[1]], linestyle='--', color='gray')
ax.plot([p2[0], p2[0]], [0, p2[1]], linestyle='--', color='gray')
ax.plot([0, p2[0]], [p2[1], p2[1]], linestyle='--', color='gray')

# Marcar y etiquetar px, p'x en el eje x
ax.text(p[0], -0.15, r"$p_x$", fontsize=12, ha='center', va='top')
ax.text(p2[0], -0.15, r"$p'_x$", fontsize=12, ha='center', va='top')

# Marcar y etiquetar py, p'y en el eje y
ax.text(-0.12, p[1], r"$p_y$", fontsize=12, ha='right', va='center')
ax.text(-0.12, p2[1], r"$p'_y$", fontsize=12, ha='right', va='center')

# Calcular ángulos para el arco (en grados) y dibujarlo
ang_p = np.degrees(np.arctan2(p[1], p[0]))
ang_p2 = np.degrees(np.arctan2(p2[1], p2[0]))
# Asegurar que theta1 < theta2 para Arc (si no, invertir)
theta1, theta2 = (ang_p2, ang_p) if ang_p2 < ang_p else (ang_p, ang_p2)
arc_radius = 0.7
arc = Arc((0,0), width=2*arc_radius, height=2*arc_radius, angle=0,
          theta1=theta1, theta2=theta2, linewidth=1.2)
ax.add_patch(arc)

# Etiqueta del ángulo alfa cerca del arco (en el punto medio)
mid_angle = (theta1 + theta2) / 2.0
mid_rad = np.radians(mid_angle)
ax.text(0.9*arc_radius*np.cos(mid_rad), 0.9*arc_radius*np.sin(mid_rad), r'$\alpha$', fontsize=16,
        ha='center', va='center')

# Limpieza de marco
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['bottom'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.set_xticks([])
ax.set_yticks([])

plt.title(r"Vectores $p$ y $p'$ con proyecciones y ángulo $\alpha$")
plt.tight_layout()

# Guardar y mostrar
plt.savefig('vectores_plot.png', dpi=150)
print("Imagen guardada como 'vectores_plot.png' en el directorio actual.")
plt.show()

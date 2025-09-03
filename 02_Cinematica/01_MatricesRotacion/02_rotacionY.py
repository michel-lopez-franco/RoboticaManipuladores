import numpy as np
import matplotlib.pyplot as plt

# Ángulo de rotación (en radianes)
theta = np.deg2rad(90)  # 90 grados

# Vector original (x, z)
x, z = 1.5, 0

# Matriz de rotación en Y
Ry = np.array([
    [np.cos(theta), 0, np.sin(theta)],
    [0, 1, 0],
    [-np.sin(theta), 0, np.cos(theta)]
])

# Vector original en 3D
v = np.array([x, 0, z])

# Vector rotado
v_rot = Ry @ v

# Mostrar ecuaciones
print("Ecuaciones de rotación en Y:")
print("x' = x*cos(theta) + z*sin(theta)")
print("z' = -x*sin(theta) + z*cos(theta)")
print(f"Valores originales: x={x}, z={z}, theta={np.rad2deg(theta)} grados")
print(f"Valores rotados: x'={v_rot[0]:.2f}, z'={v_rot[2]:.2f}")

# Graficar
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')


# Dibujar vector original
ax.quiver(0, 0, 0, v[0], v[1], v[2], color='#FFA500', label="Vector original (x, z)")
# Dibujar vector rotado
ax.quiver(0, 0, 0, v_rot[0], v_rot[1], v_rot[2], color="#ED08F5", label="Vector rotado (x', z')")

# Dibujar ejes de referencia con flechas más grandes
ax.quiver(0, 0, 0, 1., 0, 0, color="#11B5E7", alpha=0.7, linewidth=2, label="Eje X")
ax.quiver(0, 0, 0, 0, 1., 0, color="#11B5E7", alpha=0.7, linewidth=2, label="Eje Y")
ax.quiver(0, 0, 0, 0, 0, 1., color="#11B5E7", alpha=0.7, linewidth=2, label="Eje Z")

# Agregar cuadrícula
ax.grid(True)

# Mejorar límites
ax.set_xlim([-2, 2])
ax.set_ylim([-2, 2])
ax.set_zlim([-2, 2])
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('Rotación en Y con Marco de Referencia Visible')
# Agregar texto recordatorio sobre la convención de rotación
ax.text2D(0.05, 0.95, "Recuerda: la rotación es por convención antihorario", transform=ax.transAxes, fontsize=12, color='purple')


ax.legend(loc='lower left', bbox_to_anchor=(-0.3, -0.1))
plt.show()

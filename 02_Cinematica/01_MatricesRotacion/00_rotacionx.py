import numpy as np
import matplotlib.pyplot as plt

# Ángulo de rotación (en radianes)
theta = np.deg2rad(45)  # 45 grados

# Vector original (y, z)
y, z = 1, 1

# Matriz de rotación en X
Rx = np.array([
    [1, 0,           0],
    [0, np.cos(theta), -np.sin(theta)],
    [0, np.sin(theta),  np.cos(theta)]
])

# Vector original en 3D
v = np.array([0, y, z])

# Vector rotado
v_rot = Rx @ v

# Mostrar ecuaciones
print("Ecuaciones de rotación en X:")
print("y' = y*cos(theta) - z*sin(theta)")
print("z' = y*sin(theta) + z*cos(theta)")
print(f"Valores originales: y={y}, z={z}, theta={np.rad2deg(theta)} grados")
print(f"Valores rotados: y'={v_rot[1]:.2f}, z'={v_rot[2]:.2f}")

# Graficar
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')

# Dibujar vector original
ax.quiver(0, 0, 0, v[0], v[1], v[2], color='blue', label="Vector original (y, z)")
# Dibujar vector rotado
ax.quiver(0, 0, 0, v_rot[0], v_rot[1], v_rot[2], color='red', label="Vector rotado (y', z')")

# Ejes
ax.set_xlim([-2, 2])
ax.set_ylim([-2, 2])
ax.set_zlim([-2, 2])
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('Rotación en X')

ax.legend()
plt.show()
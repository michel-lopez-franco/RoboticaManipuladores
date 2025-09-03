import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
from mpl_toolkits.mplot3d import Axes3D

# Funciones de matrices de rotación
def R_x(alpha):
    return np.array([[1, 0, 0],
                     [0, np.cos(alpha), -np.sin(alpha)],
                     [0, np.sin(alpha), np.cos(alpha)]])

def R_y(beta):
    return np.array([[np.cos(beta), 0, np.sin(beta)],
                     [0, 1, 0],
                     [-np.sin(beta), 0, np.cos(beta)]])

def R_z(gamma):
    return np.array([[np.cos(gamma), -np.sin(gamma), 0],
                     [np.sin(gamma), np.cos(gamma), 0],
                     [0, 0, 1]])

# Vector original (ejes X, Y, Z)
origin = np.array([[0, 0, 0]])
axes = np.eye(3)

# Función para actualizar el gráfico con el ángulo del slider
def update(val):
    angle = slider.val
    ax.cla()  # Limpiar el gráfico
    
    # Ejes originales
    ax.quiver(*origin.T, axes[0], axes[1], axes[2], color=['r','g','b'], label='Original')
    
    # Rotaciones
    rot_x = R_x(angle) @ axes
    rot_y = R_y(angle) @ axes
    rot_z = R_z(angle) @ axes
    
    ax.quiver(*origin.T, rot_x[0], rot_x[1], rot_x[2], color='m', linestyle='--', label='Rot X')
    ax.quiver(*origin.T, rot_y[0], rot_y[1], rot_y[2], color='c', linestyle='--', label='Rot Y')
    ax.quiver(*origin.T, rot_z[0], rot_z[1], rot_z[2], color='y', linestyle='--', label='Rot Z')
    
    # Configuración del gráfico
    ax.set_xlim([-1.5, 1.5])
    ax.set_ylim([-1.5, 1.5])
    ax.set_zlim([-1.5, 1.5])
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_title(f'Rotaciones en 3D - Ángulo: {angle:.2f} rad')
    ax.legend()
    plt.draw()

# Crear la figura
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# Slider para cambiar el ángulo
ax_slider = plt.axes([0.2, 0.05, 0.6, 0.03])
slider = Slider(ax_slider, 'Ángulo', 0, 2*np.pi, valinit=np.pi/4)

# Conectar slider con la función update
slider.on_changed(update)

# Llamada inicial para mostrar
update(np.pi/4)

plt.show()

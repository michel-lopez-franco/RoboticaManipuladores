import numpy as np
import matplotlib.pyplot as plt

a1_val = 1.0  # Longitud del primer enlace
a2_val = 0.8  # Longitud del segundo enlace
q1_val = np.pi/4  # 45 grados
q2_val = np.pi/6  # 30 grados


# Función para visualizar el brazo
def plot_arm(a1_val, a2_val, q1_val, q2_val):
    # Calcular posiciones de las articulaciones
    x0, y0 = 0, 0  # Base
    x1 = a1_val * np.cos(float(q1_val))
    y1 = a1_val * np.sin(float(q1_val))
    x2 = x1 + a2_val * np.cos(float(q1_val + q2_val))
    y2 = y1 + a2_val * np.sin(float(q1_val + q2_val))
    
    # Crear la figura
    plt.figure(figsize=(10, 8))
    
    # Dibujar los enlaces
    plt.plot([x0, x1], [y0, y1], 'b-', linewidth=5, label='Enlace 1')
    plt.plot([x1, x2], [y1, y2], 'r-', linewidth=5, label='Enlace 2')
    
    # Dibujar las articulaciones
    plt.plot(x0, y0, 'ko', markersize=10, label='Base')
    plt.plot(x1, y1, 'go', markersize=8, label='Articulación 1')
    plt.plot(x2, y2, 'ro', markersize=8, label='Efector final')
    
    # Añadir anotaciones
    plt.annotate(f'q₁ = {q1_val*180/np.pi:.1f}°', xy=(x0+0.1, y0+0.1), fontsize=12)
    plt.annotate(f'q₂ = {q2_val*180/np.pi:.1f}°', xy=(x1+0.1, y1+0.1), fontsize=12)
    plt.annotate(f'a₁ = {a1_val}', xy=((x0 + x1)/2, (y0 + y1)/2 + 0.1), fontsize=12, ha='center')
    plt.annotate(f'a₂ = {a2_val}', xy=((x1 + x2)/2, (y1 + y2)/2 + 0.1), fontsize=12, ha='center')

    # Configurar la gráfica
    plt.grid(True, alpha=0.3)
    plt.axis('equal')
    plt.xlabel('X', fontsize=14)
    plt.ylabel('Y', fontsize=14)
    plt.title('Brazo Planar de Dos Enlaces', fontsize=16)
    plt.legend()
    
    # Mostrar coordenadas del efector final
    plt.text(0.05, 0.95, f'Efector final: ({x2:.3f}, {y2:.3f})', 
             transform=plt.gca().transAxes, fontsize=12, 
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    plt.tight_layout()
    plt.show()

# Visualizar el ejemplo
plot_arm(a1_val, a2_val, q1_val, q2_val)
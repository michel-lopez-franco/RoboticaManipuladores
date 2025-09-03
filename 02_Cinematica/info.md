# ¿Qué es la Cinemática Directa (Forward Kinematics)?

La **cinemática directa** (o *forward kinematics* en inglés) es un concepto fundamental en robótica, gráficos por computadora y mecánica. Consiste en el proceso de determinar la **posición y orientación** del extremo de un manipulador robótico (como el efector final de un brazo robótico) a partir de las **posiciones conocidas** de sus articulaciones o juntas. Esencialmente, transforma las variables articulares (ángulos o desplazamientos) en coordenadas espaciales del efector final.

## Conceptos Clave
- **Entrada**: Ángulos de rotación (θ₁, θ₂, etc.) o desplazamientos lineales de las juntas.
- **Salida**: Posición (x, y, z) y orientación (representada por una **matriz de transformación homogénea** que combina rotaciones y traslaciones).
- **Método**: Se basa en la composición de transformaciones geométricas, utilizando trigonometría y álgebra lineal para propagar las posiciones desde la base hasta el efector final.

## Aplicaciones
- **Simulación de robots**: Para predecir el movimiento en entornos virtuales.
- **Animación 3D**: En videojuegos o películas para modelar articulaciones.
- **Control de movimiento**: En sistemas de manufactura automatizada para planificar trayectorias.
- **Análisis de mecanismos**: En ingeniería para evaluar el alcance y la maniobrabilidad de robots.

## Ejemplo Simple: Brazo Robótico 2D
Considera un brazo robótico planar con dos eslabones de longitudes $L_1$ y $L_2$, y dos juntas rotacionales con ángulos $\theta_1$ y $\theta_2$.

La posición del efector final se calcula mediante trigonometría:

$$
x = L_1 \cos(\theta_1) + L_2 \cos(\theta_1 + \theta_2)
$$

$$
y = L_1 \sin(\theta_1) + L_2 \sin(\theta_1 + \theta_2)
$$

- Si $\theta_1 = 0^\circ$ y $\theta_2 = 90^\circ$, el efector se encuentra en $(L_1 + L_2, 0)$.

- Para un brazo 3D, se extiende a matrices de rotación (e.g., usando convenciones como Denavit-Hartenberg).

## Notas Importantes
- **Determinista**: Dadas las entradas, la salida es única y predecible.
- **Contraste con Cinemática Inversa**: La inversa calcula las juntas necesarias para una posición deseada, lo cual es más complejo y puede tener múltiples soluciones o ninguna.
- **Implementación en Código**: En Python, se puede usar bibliotecas como NumPy para matrices o ROS (Robot Operating System) para simulaciones. Ejemplo básico:

```python
import numpy as np

def forward_kinematics(theta1, theta2, L1, L2):
    x = L1 * np.cos(theta1) + L2 * np.cos(theta1 + theta2)
    y = L1 * np.sin(theta1) + L2 * np.sin(theta1 + theta2)
    return x, y
```

Esta descripción resalta la importancia de la cinemática directa como base para el control y diseño de robots, facilitando la transición a conceptos más avanzados como la dinámica o el control PID.




# Nota:

## ¿Las matrices de rotación giran en sentido horario o antihorario?

En robótica y matemáticas, las **matrices de rotación** suelen definirse para realizar giros **antihorario** (contrario a las manecillas del reloj) alrededor del origen, especialmente en el plano XY. Por ejemplo, la matriz de rotación en 2D para un ángulo $\theta$ es:

$$
R(\theta) = 
\begin{bmatrix}
\cos\theta & -\sin\theta \\
\sin\theta & \cos\theta
\end{bmatrix}
$$

Esta matriz rota un vector en sentido **antihorario** por el ángulo $\theta$. Si se desea una rotación en sentido **horario**, se usa $-\theta$ en la matriz.

**Resumen:**  
- $\theta > 0$ → rotación antihoraria  
- $\theta < 0$ → rotación horaria

La convención puede variar en algunos contextos, pero en la mayoría de aplicaciones de robótica y gráficos por computadora se utiliza la rotación antihoraria como estándar.
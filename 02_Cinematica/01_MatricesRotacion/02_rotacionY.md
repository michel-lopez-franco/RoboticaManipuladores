## ¿Por qué el negativo en la matriz de rotación en Y?

La matriz de rotación alrededor del eje Y se define como:

$$
R_y(\theta) = 
\begin{bmatrix}
\cos\theta & 0 & \sin\theta \\
0 & 1 & 0 \\
-\sin\theta & 0 & \cos\theta
\end{bmatrix}
$$

El signo negativo en la posición (3,1) de la matriz se debe a la convención de rotación antihoraria (sentido positivo) según la regla de la mano derecha. 

Cuando se rota un punto alrededor del eje Y, el componente Z disminuye a medida que el componente X aumenta, lo que se refleja en el término $-\sin\theta$.

### Ejemplo

Supongamos que tenemos el punto $\mathbf{p} = [1, 0, 0]^T$ y queremos rotarlo $90^\circ$ alrededor del eje Y:

$$
\theta = 90^\circ \rightarrow \cos\theta = 0,\ \sin\theta = 1
$$

$$
R_y(90^\circ) = 
\begin{bmatrix}
0 & 0 & 1 \\
0 & 1 & 0 \\
-1 & 0 & 0
\end{bmatrix}
$$

Multiplicamos la matriz por el vector:

$$
R_y(90^\circ) \cdot \mathbf{p} =
\begin{bmatrix}
0 & 0 & 1 \\
0 & 1 & 0 \\
-1 & 0 & 0
\end{bmatrix}
\begin{bmatrix}
1 \\ 0 \\ 0
\end{bmatrix}
=
\begin{bmatrix}
0 \\
0 \\
-1
\end{bmatrix}
$$

El punto rotado es $[0, 0, -1]^T$, lo que muestra cómo el signo negativo afecta la dirección del eje Z tras la rotación.

### Visualización del Marco de Referencia

Para una mejor comprensión visual, puedes ejecutar el script Python `02_rotaciony.py` en la carpeta `01_MatricesRotacion/`. Este script muestra la rotación de un vector en el plano XZ alrededor del eje Y, incluyendo el marco de referencia con los ejes X, Y y Z.

El script utiliza matplotlib para graficar:
- El vector original en azul.
- El vector rotado en rojo.
- Los ejes de referencia en negro translúcido.

Ejecuta el script para ver la visualización interactiva.




### ¿Dónde queda el punto $[1, 0, 0]^T$ tras rotar $90^\circ$ en Y?

Al aplicar la matriz de rotación $R_y(90^\circ)$ al punto $[1, 0, 0]^T$, obtenemos:

$$
R_y(90^\circ) \cdot [1, 0, 0]^T = [0, 0, -1]^T
$$

Esto significa que el punto, originalmente sobre el eje X positivo, tras rotar $90^\circ$ alrededor del eje Y, se ubica sobre el eje Z negativo.


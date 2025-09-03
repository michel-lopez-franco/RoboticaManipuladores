
## Rotación en el eje X

La **rotación en el eje X** consiste en girar un objeto alrededor del eje horizontal (X) en un espacio tridimensional. Este concepto es fundamental en gráficos 3D, animaciones y matemáticas.

### Matriz de rotación en X

Para rotar un punto $(x, y, z)$ alrededor del eje X por un ángulo $\theta$, se utiliza la siguiente **matriz de rotación**:

$$
R_x(\theta) =
\begin{bmatrix}
1 & 0 & 0 \\
0 & \cos\theta & -\sin\theta \\
0 & \sin\theta & \cos\theta
\end{bmatrix}
$$

La transformación se realiza multiplicando la matriz por el vector de coordenadas:

$$
\begin{bmatrix}
x' \\
y' \\
z'
\end{bmatrix}
=
R_x(\theta)
\begin{bmatrix}
x \\
y \\
z
\end{bmatrix}
$$

### Ecuaciones de la transformación

$$
\begin{align*}
x' &= x \\
y' &= y \cos\theta - z \sin\theta \\
z' &= y \sin\theta + z \cos\theta
\end{align*}
$$

### Ejemplo en pseudocódigo

```pseudo
x_prime = x
y_prime = y * cos(theta) - z * sin(theta)
z_prime = y * sin(theta) + z * cos(theta)
```

### Analogía

Imagina una regla apoyada sobre una mesa (eje X). Si la giras hacia arriba o abajo, estás rotando alrededor del eje X.

### Consideraciones

- El ángulo $\theta$ debe estar en **radianes** para funciones trigonométricas en la mayoría de lenguajes.
- La rotación afecta solo los valores de **Y** y **Z**; **X** permanece igual.


## ¿Cómo se obtiene la matriz de rotación?

La matriz de rotación se deriva considerando cómo cambian las coordenadas de un punto al girarlo alrededor de un eje. Para el eje X, se parte de las ecuaciones paramétricas de la rotación en el plano YZ:

Si un punto tiene coordenadas $(y, z)$, al rotarlo por un ángulo $\theta$ en el plano YZ, sus nuevas coordenadas serán:

$$
\begin{align*}
y' &= y \cos\theta - z \sin\theta \\
z' &= y \sin\theta + z \cos\theta
\end{align*}
$$

El valor de $x$ permanece igual porque el giro es alrededor del eje X. Estas ecuaciones se pueden expresar en forma matricial:

$$
\begin{bmatrix}
x' \\
y' \\
z'
\end{bmatrix}
=
\begin{bmatrix}
1 & 0 & 0 \\
0 & \cos\theta & -\sin\theta \\
0 & \sin\theta & \cos\theta
\end{bmatrix}
\begin{bmatrix}
x \\
y \\
z
\end{bmatrix}
$$

Así se obtiene la matriz de rotación para el eje X, que permite transformar cualquier punto en el espacio tridimensional mediante multiplicación matricial.


## Rotación en el eje Y

La **rotación en el eje Y** implica girar un objeto alrededor del eje vertical (Y) en el espacio tridimensional. Es esencial en robótica y gráficos computacionales para modificar la orientación de objetos.

### Matriz de rotación en Y

Para rotar un punto $(x, y, z)$ alrededor del eje Y por un ángulo $\theta$, se utiliza la siguiente matriz:

$$
R_y(\theta) =
\begin{bmatrix}
\cos\theta & 0 & \sin\theta \\
0 & 1 & 0 \\
-\sin\theta & 0 & \cos\theta
\end{bmatrix}
$$

La transformación se realiza multiplicando la matriz por el vector de coordenadas:

$$
\begin{bmatrix}
x' \\
y' \\
z'
\end{bmatrix}
=
R_y(\theta)
\begin{bmatrix}
x \\
y \\
z
\end{bmatrix}
$$

### Ecuaciones de la transformación

$$
\begin{align*}
x' &= x \cos\theta + z \sin\theta \\
y' &= y \\
z' &= -x \sin\theta + z \cos\theta
\end{align*}
$$

### Ejemplo en pseudocódigo

```pseudo
x_prime = x * cos(theta) + z * sin(theta)
y_prime = y
z_prime = -x * sin(theta) + z * cos(theta)
```

### Analogía

Imagina una regla de pie sobre la mesa (eje Y). Si la giras hacia la izquierda o derecha, estás rotando alrededor del eje Y.

### Consideraciones

- El ángulo $\theta$ debe estar en **radianes**.
- La rotación afecta solo los valores de **X** y **Z**; **Y** permanece igual.


## ¿Cómo se obtiene la matriz de rotación en Y?

La matriz de rotación en Y se deriva observando cómo cambian las coordenadas de un punto al girarlo en el plano XZ. Si un punto tiene coordenadas $(x, z)$, al rotarlo por un ángulo $\theta$ en el plano XZ, sus nuevas coordenadas serán:

$$
\begin{align*}
x' &= x \cos\theta + z \sin\theta \\
z' &= -x \sin\theta + z \cos\theta
\end{align*}
$$

El valor de $y$ permanece igual porque el giro es alrededor del eje Y. Estas ecuaciones se pueden expresar en forma matricial:

$$
\begin{bmatrix}
x' \\
y' \\
z'
\end{bmatrix}
=
\begin{bmatrix}
\cos\theta & 0 & \sin\theta \\
0 & 1 & 0 \\
-\sin\theta & 0 & \cos\theta
\end{bmatrix}
\begin{bmatrix}
x \\
y \\
z
\end{bmatrix}
$$

Así se obtiene la matriz de rotación para el eje Y, útil para transformar puntos en el espacio tridimensional mediante multiplicación matricial.



## Rotación en el eje Z

La **rotación en el eje Z** consiste en girar un objeto alrededor del eje perpendicular al plano XY (Z) en un espacio tridimensional. Es común en aplicaciones de robótica, gráficos y física.

### Matriz de rotación en Z

Para rotar un punto $(x, y, z)$ alrededor del eje Z por un ángulo $\theta$, se utiliza la siguiente matriz:

$$
R_z(\theta) =
\begin{bmatrix}
\cos\theta & -\sin\theta & 0 \\
\sin\theta & \cos\theta & 0 \\
0 & 0 & 1
\end{bmatrix}
$$

La transformación se realiza multiplicando la matriz por el vector de coordenadas:

$$
\begin{bmatrix}
x' \\
y' \\
z'
\end{bmatrix}
=
R_z(\theta)
\begin{bmatrix}
x \\
y \\
z
\end{bmatrix}
$$

### Ecuaciones de la transformación

$$
\begin{align*}
x' &= x \cos\theta - y \sin\theta \\
y' &= x \sin\theta + y \cos\theta \\
z' &= z
\end{align*}
$$

### Ejemplo en pseudocódigo

```pseudo
x_prime = x * cos(theta) - y * sin(theta)
y_prime = x * sin(theta) + y * cos(theta)
z_prime = z
```

### Analogía

Imagina una regla atravesando la mesa de arriba a abajo (eje Z). Si giras la regla sobre la mesa, estás rotando alrededor del eje Z.

### Consideraciones

- El ángulo $\theta$ debe estar en **radianes**.
- La rotación afecta solo los valores de **X** y **Y**; **Z** permanece igual.


## ¿Cómo se obtiene la matriz de rotación en Z?

La matriz de rotación en Z se deriva observando cómo cambian las coordenadas de un punto al girarlo en el plano XY. Si un punto tiene coordenadas $(x, y)$, al rotarlo por un ángulo $\theta$ en el plano XY, sus nuevas coordenadas serán:

$$
\begin{align*}
x' &= x \cos\theta - y \sin\theta \\
y' &= x \sin\theta + y \cos\theta
\end{align*}
$$

El valor de $z$ permanece igual porque el giro es alrededor del eje Z. Estas ecuaciones se pueden expresar en forma matricial:

$$
\begin{bmatrix}
x' \\
y' \\
z'
\end{bmatrix}
=
\begin{bmatrix}
\cos\theta & -\sin\theta & 0 \\
\sin\theta & \cos\theta & 0 \\
0 & 0 & 1
\end{bmatrix}
\begin{bmatrix}
x \\
y \\
z
\end{bmatrix}
$$

Así se obtiene la matriz de rotación para el eje Z, que permite transformar puntos en el espacio tridimensional mediante multiplicación matricial.


## Rotación antihorario y horario en el eje Y

La dirección de la rotación depende del signo del ángulo $\theta$:

- **Antihorario** (sentido positivo): Se utiliza la matriz estándar de rotación en Y.
- **Horario** (sentido negativo): Se usa el mismo formato de matriz, pero con $-\theta$.

### Matriz de rotación antihorario en Y

$$
R_y(\theta) =
\begin{bmatrix}
\cos\theta & 0 & \sin\theta \\
0 & 1 & 0 \\
-\sin\theta & 0 & \cos\theta
\end{bmatrix}
$$

### Matriz de rotación horario en Y

Para rotar en sentido horario, se reemplaza $\theta$ por $-\theta$:

$$
R_y(-\theta) =
\begin{bmatrix}
\cos(-\theta) & 0 & \sin(-\theta) \\
0 & 1 & 0 \\
-\sin(-\theta) & 0 & \cos(-\theta)
\end{bmatrix}
$$

Usando las identidades trigonométricas $\cos(-\theta) = \cos\theta$ y $\sin(-\theta) = -\sin\theta$, la matriz queda:

$$
R_y(-\theta) =
\begin{bmatrix}
\cos\theta & 0 & -\sin\theta \\
0 & 1 & 0 \\
\sin\theta & 0 & \cos\theta
\end{bmatrix}
$$

### Ecuaciones de la transformación horario

$$
\begin{align*}
x' &= x \cos\theta - z \sin\theta \\
y' &= y \\
z' &= x \sin\theta + z \cos\theta
\end{align*}
$$

### Ejemplo en pseudocódigo (rotación horario)

```pseudo
x_prime = x * cos(theta) - z * sin(theta)
y_prime = y
z_prime = x * sin(theta) + z * cos(theta)
```

Estas matrices permiten elegir el sentido de rotación según la aplicación.


Convención de signos para rotaciones
Por regla general, el sentido positivo para ángulos de rotación sigue la regla de la mano derecha: al rotar alrededor de un eje, si los dedos de la mano derecha se curvan en el sentido del giro, el pulgar señala la dirección positiva del eje.

Un ángulo positivo implica rotación antihoraria respecto al eje, mientras que el negativo representa una rotación horaria.



### Nota:

Convención Denavit–Hartenberg
La parametrización estándar para cadenas cinemáticas (por ejemplo, brazos robóticos) establece convenciones para:

La dirección de los ejes $z$ (normalmente coincide con el eje de la articulación).

El sentido positivo de los ángulos articulares $(\theta)$.

El sentido de traslaciones y desplazamientos lineales.

# Localización de la posición de un cuerpo rígido en el espacio XYZ

Para localizar la posición de un cuerpo rígido en el espacio tridimensional (XYZ), es necesario definir un sistema de coordenadas y utilizar vectores y matrices para describir su ubicación y orientación.

## 1. Posición

La posición de un cuerpo rígido se representa mediante un **vector de posición**:

$$
\mathbf{p} = 
\begin{bmatrix}
x \\
y \\
z
\end{bmatrix}
$$

Donde $x$, $y$ y $z$ son las coordenadas del punto de referencia del cuerpo rígido en el espacio.

## 2. Orientación

La orientación se puede describir usando una **matriz de rotación** $R$:

$$
R = 
\begin{bmatrix}
r_{11} & r_{12} & r_{13} \\
r_{21} & r_{22} & r_{23} \\
r_{31} & r_{32} & r_{33}
\end{bmatrix}
$$

Esta matriz transforma vectores del sistema de coordenadas del cuerpo al sistema global.

## 3. Transformación homogénea

Para combinar posición y orientación, se utiliza la **matriz de transformación homogénea** $T$:

$$
T = 
\begin{bmatrix}
R & \mathbf{p} \\
0 & 1
\end{bmatrix}
=
\begin{bmatrix}
r_{11} & r_{12} & r_{13} & x \\
r_{21} & r_{22} & r_{23} & y \\
r_{31} & r_{32} & r_{33} & z \\
0 & 0 & 0 & 1
\end{bmatrix}
$$

Esta matriz permite transformar puntos y vectores entre sistemas de coordenadas.

## 4. Ejemplo de localización

Si tienes un punto $P$ en el sistema local del cuerpo rígido, su posición en el sistema global se calcula como:

$$
P_{global} = T \cdot P_{local}
$$

Donde $P_{local}$ es un vector columna $[x_{local}, y_{local}, z_{local}, 1]^T$.

---



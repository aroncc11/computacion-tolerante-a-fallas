# checkpoint.py

Este script implementa un sistema simple de registro de usuarios con tolerancia a fallos utilizando archivos de checkpoint.

## ¿Qué hace?

- Solicita al usuario que ingrese su nombre de usuario.
- Lleva un registro del número de visitas de cada usuario en un archivo llamado `usuarios.pkl` usando la librería `pickle`.
- Si el usuario es nuevo, lo agrega al registro.
- Incrementa el contador de visitas cada vez que el usuario ejecuta el programa.
- Simula un fallo del sistema con una probabilidad del 20% para demostrar la utilidad del checkpoint: si el programa falla, los datos no se pierden y se pueden recuperar en la siguiente ejecución.

## ¿Cómo funciona?

1. **Carga de checkpoint:**  
   Al iniciar, el programa intenta cargar los datos guardados previamente desde `usuarios.pkl`.

2. **Registro de usuario:**  
   Solicita el nombre de usuario y actualiza el número de visitas.

3. **Guardado de checkpoint:**  
   Guarda el estado actualizado de los usuarios en `usuarios.pkl` después de cada ejecución.

4. **Simulación de fallo:**  
   Con un 20% de probabilidad, el programa simula un fallo y termina abruptamente.

## Uso

Ejecuta el script en la terminal:

```
python checkpoint.py
```

Cada vez que lo ejecutes, el contador de visitas para el usuario ingresado aumentará y los datos se mantendrán incluso si ocurre un fallo simulado.

---
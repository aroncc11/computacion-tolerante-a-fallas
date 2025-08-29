import pickle
import os
import random
import sys

CHECKPOINT_FILE = "usuarios.pkl"

def save_checkpoint(data):
    with open(CHECKPOINT_FILE, "wb") as f:
        pickle.dump(data, f)

def load_checkpoint():
    if os.path.exists(CHECKPOINT_FILE):
        with open(CHECKPOINT_FILE, "rb") as f:
            return pickle.load(f)
    return {}

# Cargamos usuarios guardados
usuarios = load_checkpoint()

# Pedimos nombre de usuario
nombre = input("Ingresa tu nombre de usuario: ")

# Si es nuevo, inicializamos
if nombre not in usuarios:
    usuarios[nombre] = {"visitas": 0}

# Incrementamos visitas del usuario
usuarios[nombre]["visitas"] += 1
print(f" Hola {nombre}, esta es tu visita #{usuarios[nombre]['visitas']}")

# Guardamos checkpoint general
save_checkpoint(usuarios)

# Simulamos fallo aleatorio (20% de probabilidad)
if random.random() < 0.2:
    print("Simulación de fallo del sistema (como si se hubiera caído el servidor).")
    sys.exit(1)

print(" Programa terminó normalmente.")
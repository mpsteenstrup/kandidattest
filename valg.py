import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D

# --- Data Simuering (Svarer til dine Y og X lister i Maple) ---
# Her antager jeg 3 kandidater med tilfældige koordinater mellem 0 og 5
Y = np.random.uniform(0, 5, (3, 3)) 
farveListe = ['blue', 'green', 'red'] # Farverne fra din farveListe
X_kategorier = [0, 1, 2] # Indeks til farveListe

# Dit eget punkt (punkter_me)
mit_punkt = [2, 3, 2]

# --- Opsætning af figuren ---
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# 1. Plot kandidaterne (seq-delen i Maple)
for i in range(len(Y)):
    ax.scatter(Y[i, 0], Y[i, 1], Y[i, 2], 
               color=farveListe[X_kategorier[i]], 
               s=200, # Symbolsize
               marker='o', 
               label=f'Kandidat {i+1}')

# 2. Plot "mig" (punkter_me)
ax.scatter(mit_punkt[0], mit_punkt[1], mit_punkt[2], 
           color='magenta', 
           s=400, # Større symbolsize
           marker='o', 
           edgecolor='black',
           label='Mig')

# --- Formatering (Titler, Labels og Font) ---
ax.set_title("Kandidattest Visualisering", fontsize=20, fontweight='bold', family='serif')
ax.set_xlabel("Boligskat", fontsize=14, fontweight='bold')
ax.set_ylabel("Ukraine", fontsize=14, fontweight='bold')
ax.set_zlabel("Storebededag", fontsize=14, fontweight='bold')

# Sæt aksernes grænser (view = [0..5, 0..5, 0..5])
ax.set_xlim(0, 5)
ax.set_ylim(0, 5)
ax.set_zlim(0, 5)

plt.legend()
plt.show()

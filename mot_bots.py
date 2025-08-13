import sys
import subprocess

# --- Étape 1 : installer wordfreq si besoin ---
try:
    from wordfreq import top_n_list, zipf_frequency
except ImportError:
    print("Module 'wordfreq' non trouvé. Installation en cours...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "wordfreq"])
    from wordfreq import top_n_list, zipf_frequency

# --- Étape 2 : récupérer la liste des mots ---
print("Récupération des mots français...")
mots = top_n_list("fr", 50000)  # 50 000 mots les plus fréquents

# --- Étape 3 : filtrer ---
mots_frequents = [
    w for w in mots
    if zipf_frequency(w, "fr") >= 3.5       # garder les mots fréquents
    and w.isalpha()                          # enlever les mots avec chiffres
    and len(w) > 2                           # enlever les mots de 1 ou 2 lettres
]

# --- Étape 4 : sauvegarder dans un fichier ---
with open("liste_mots_fr.txt", "w", encoding="utf-8") as f:
    for mot in mots_frequents:
        f.write(mot + "\n")

print(f"✅ Liste sauvegardée dans 'liste_mots_fr.txt' ({len(mots_frequents)} mots)")
def repr():
    return mots_frequents
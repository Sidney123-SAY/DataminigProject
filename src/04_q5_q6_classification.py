import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import RepeatedStratifiedKFold, StratifiedKFold, cross_val_score, cross_val_predict
from sklearn.metrics import confusion_matrix, precision_score, recall_score, f1_score, roc_auc_score

# ------------------------------------------------------------------
# Q5 et Q6 : "ce local a-t-il le profil d'une boutique qui marche ?"
# Méthode : kNN (cours "Les k plus proches voisins")
# Évaluation : cours "Évaluer un modèle" (matrice, précision, rappel, F1, seuil, AUC)
# ------------------------------------------------------------------
K_CHOISI = 7          # <-- k retenu après lecture du tableau (étape 2)
SEUIL_CHOISI = 0.7    # <-- seuil de décision retenu après lecture du tableau (étape 4)

FICHIER = "data/clean/boutiques_clean.csv"   # <-- le fichier propre produit par A (à adapter si son nom diffère)
COLS = ["surface_m2", "passage_pietons_jour", "concurrents_300m"]   # connues AVANT l'ouverture

# ---------- 0. Charger et contrôler le fichier de A ----------
if not os.path.exists(FICHIER):
    dossier = os.path.dirname(FICHIER)
    print(f"ERREUR : fichier introuvable : {FICHIER}")
    print("Fichiers présents dans", dossier, ":", os.listdir(dossier) if os.path.isdir(dossier) else "(dossier absent)")
    print("-> Corrigez la ligne FICHIER en haut du script.")
    raise SystemExit
b = pd.read_csv(FICHIER, sep=None, engine="python")      # détecte tout seul , ou ;
manquantes = [c for c in COLS + ["ca_moyen_2024"] if c not in b.columns]
if manquantes:
    print("ERREUR : colonnes introuvables :", manquantes)
    print("Colonnes du fichier :", list(b.columns))
    print("-> Adaptez COLS (ou renommez les colonnes) en haut du script.")
    raise SystemExit
avant = len(b)
b = b.dropna(subset=COLS + ["ca_moyen_2024"])
b = b[b["ca_moyen_2024"] > 0]                           # CA vide ou -1 : boutique exclue
# on prend ca_moyen_2024 (moyenne des 12 mois de ventes) comme dans toutes les autres questions
print(f"Fichier : {FICHIER} | {avant} lignes, {len(b)} boutiques utilisables (CA connu)\n")
LOCAL = pd.DataFrame({"surface_m2": [95], "passage_pietons_jour": [4200], "concurrents_300m": [2]})

# ---------- 1. Définir "une boutique qui marche" ----------
seuil_ca = b["ca_moyen_2024"].median()
y = (b["ca_moyen_2024"] >= seuil_ca).astype(int)
X = b[COLS]
print(f"Seuil CA = {seuil_ca:,.0f} EUR/mois -> {y.sum()} boutiques 'qui marchent' sur {len(y)}")
print(f"Référence 'tout dire OUI' : {y.mean():.0%} de bonnes réponses\n")

def modele(k):
    # Le pipeline standardise DANS chaque tour de validation (pas de fuite de données)
    return make_pipeline(StandardScaler(), KNeighborsClassifier(k))

# ---------- 2. Choisir k (validation croisée 5 paquets x 20 répétitions) ----------
cv = RepeatedStratifiedKFold(n_splits=5, n_repeats=20, random_state=42)
lignes = []
for k in [1, 3, 5, 7, 9, 11, 13, 15, 21]:
    r = {"k": k}
    for nom, sc in [("exactitude", "accuracy"), ("precision", "precision"),
                    ("rappel", "recall"), ("f1", "f1"), ("auc", "roc_auc")]:
        s = cross_val_score(modele(k), X, y, cv=cv, scoring=sc)
        r[nom] = round(s.mean(), 3)
        if nom == "exactitude":
            r["ecart_type"] = round(s.std(), 3)
    lignes.append(r)
tableau_k = pd.DataFrame(lignes)
print("Choix de k (moyenne sur 100 tours de validation croisée)")
print(tableau_k.to_string(index=False))

os.makedirs("outputs/figures", exist_ok=True)
plt.figure(figsize=(6, 3.8))
plt.plot(tableau_k["k"], tableau_k["exactitude"], marker="o", label="exactitude")
plt.plot(tableau_k["k"], tableau_k["precision"], marker="o", label="précision")
plt.plot(tableau_k["k"], tableau_k["f1"], marker="o", label="F1")
plt.axvline(K_CHOISI, color="grey", linestyle="--")
plt.xlabel("k (nombre de voisins)"); plt.ylabel("score en validation croisée")
plt.title("Choix de k"); plt.legend(); plt.tight_layout()
plt.savefig("outputs/figures/q5_choix_k.png", dpi=150); plt.close()

# ---------- 3. Q5 : le local de 95 m2 ----------
m = modele(K_CHOISI).fit(X, y)
proba_local = m.predict_proba(LOCAL)[0, 1]
voisins = m[-1].kneighbors(m[0].transform(LOCAL), return_distance=False)[0]
print(f"\nk = {K_CHOISI} : le local a {proba_local:.0%} de chances de marcher "
      f"({int(round(proba_local * K_CHOISI))} voisins sur {K_CHOISI} marchent)")
print("Ses voisins les plus proches :")
print(b.iloc[voisins][["boutique_id"] + COLS + ["ca_moyen_2024"]].round(0).to_string(index=False))

# robustesse : et si on change la définition de "marche" ?
print("\nTest : autre définition de 'marche'")
for q in [0.4, 0.5, 0.6]:
    s = b["ca_moyen_2024"].quantile(q)
    y2 = (b["ca_moyen_2024"] >= s).astype(int)
    p2 = modele(K_CHOISI).fit(X, y2).predict_proba(LOCAL)[0, 1]
    print(f"  seuil = quantile {q:.0%} ({s:,.0f} EUR) : proba du local = {p2:.0%}")

# ---------- 4. Q6 : erreurs selon le seuil de décision ----------
# probabilité de chaque boutique calculée SANS l'avoir vue, moyenne sur 20 découpages
proba = np.zeros(len(y))
for r in range(20):
    cv1 = StratifiedKFold(5, shuffle=True, random_state=r)
    proba += cross_val_predict(modele(K_CHOISI), X, y, cv=cv1, method="predict_proba")[:, 1]
proba /= 20
print(f"\nAUC (classement, sans seuil) : {roc_auc_score(y, proba):.3f}")

def evaluer(seuil):
    pred = (proba >= seuil).astype(int)
    vn, fp, fn, vp = confusion_matrix(y, pred).ravel()      # (vérité, prédiction)
    return dict(seuil=seuil, signales=vp + fp, faux_positifs=fp, faux_negatifs=fn,
                erreurs_sur_10=round((fp + fn) / len(y) * 10, 1),
                precision=round(vp / (vp + fp), 2) if vp + fp else np.nan,
                rappel=round(vp / (vp + fn), 2), f1=round(f1_score(y, pred), 2))
tableau_seuil = pd.DataFrame([evaluer(s) for s in [0.4, 0.5, 0.6, 0.7, 0.8]])
print(tableau_seuil.to_string(index=False))

# matrice de confusion au seuil choisi
cm = confusion_matrix(y, (proba >= SEUIL_CHOISI).astype(int))
fig, ax = plt.subplots(figsize=(4.2, 3.6))
ax.imshow(cm, cmap="Blues")
for i in range(2):
    for j in range(2):
        ax.text(j, i, cm[i, j], ha="center", va="center", fontsize=16)
ax.set_xticks([0, 1], ["dit NON", "dit OUI"])
ax.set_yticks([0, 1], ["en réalité\nne marche pas", "en réalité\nmarche"])
ax.set_title(f"Matrice de confusion (seuil {SEUIL_CHOISI:.0%})")
plt.tight_layout(); plt.savefig("outputs/figures/q6_confusion.png", dpi=150)
plt.close()

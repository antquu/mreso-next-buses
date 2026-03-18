

# MRESO Next Buses

**Affiche en temps réel les prochains passages de bus à Grenoble depuis l'API MRESO, avec support de multiples lignes et interface console dynamique.**

---

## 🚍 Fonctionnalités

* Affichage en temps réel des prochains passages de bus pour les lignes choisies.
* Regroupement par ligne et direction.
* Mise à jour automatique toutes les 30 secondes.
* Affichage des minutes restantes ou de l’heure si passage > 30 minutes.
* Mode “blink” pour les bus qui arrivent immédiatement (0 min).
* Commandes clavier pour tester (`test0`) ou réinitialiser (`reset`).

---

## ⚙️ Prérequis

* Python 3.8+
* Modules Python : `requests`

  ```bash
  pip install requests
  ```

---

## 🛠 Installation

1. Clone le repo :

   ```bash
   git clone https://github.com/antquu/mreso-next-buses.git
   cd mreso-next-buses
   ```

2. Modifier le script `main.py` pour ajouter votre `CLUSTER_CODE` (code de la station) :

   ```python
   CLUSTER_CODE = "SEM:GENGARES"
   ```

3. Définir les lignes que vous voulez suivre dans `LINES_WANTED` :

   ```python
   LINES_WANTED = ["A", "D", "C1", "C11", "84", ...]
   ```

---

## ▶️ Utilisation

Lancer le script :

```bash
python main.py
```

* Le tableau se met à jour automatiquement toutes les 30 secondes.
* Pour tester un bus à 0 min : tapez `test0` et appuyez sur `Entrée`.
* Pour réinitialiser le test : tapez `reset` et appuyez sur `Entrée`.

---

## 🖼 Aperçu de l’interface

![Console Screenshot 1](./images/screenshot1.png)
![Console Screenshot 2](./images/screenshot2.png)


---

## 🔧 Personnalisation

* **CLUSTER_CODE** : code de la station (obtenable en contactant l’auteur).
* **LINES_WANTED** : liste des lignes que vous voulez suivre.
* **FORCE_TEST_ZERO** : activer/désactiver le test du passage immédiat.

---

## 💡 Aide / FAQ

**Q : Pourquoi certains bus n’apparaissent pas ?**
R : Vérifiez que la ligne est incluse dans `LINES_WANTED` et que le `CLUSTER_CODE` correspond à votre station.

**Q : Puis-je suivre une autre ville ?**
R : Oui, changez le `CLUSTER_CODE` pour la station désirée.

---

## 📜 Licence

MIT License — libre d’utilisation et de modification.

---

## Lancement du jeu

Python et Git doivent être installés sur l'ordinateur.

1. Cloner le dépôt GitHub depuis le terminal :

```bash
git clone https://github.com/eliavrlt/projet-poo.git
```

2. Se placer dans le dossier du projet :

```bash
cd projet-poo
```

3. Lancer le jeu :

```bash
python main.py
```

## Lancement des tests

Pour tester une classe, utiliser la commande suivante :

```bash
python -m tests.test_{nom_classe}
```

Par exemple, pour tester la classe Joueur :

```bash
python -m tests.test_joueur
```

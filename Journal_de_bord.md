### Difficulté n°1 — Répartition des tâches et interdépendance des classes

L'une des premières difficultés rencontrées concerne l'organisation du travail au sein du groupe. En effet, bien que le projet puisse être décomposé en plusieurs parties (gestion des établissements, des joueurs, moteur de jeu, interface et intelligence artificielle), celles-ci ne sont pas totalement indépendantes.

Certaines fonctionnalités nécessitent l'utilisation de classes ou de méthodes développées par d'autres membres du groupe. Par exemple, la gestion des achats dépend des classes `Joueur`, `Ville` et `Reserve`, tandis que le moteur de jeu doit interagir avec les établissements pour appliquer leurs effets.

Ainsi, une répartition classique du travail, dans laquelle chaque membre développe entièrement une partie avant de réunir les différents codes, présente un risque de blocage : certains membres pourraient être contraints d'attendre que d'autres aient terminé leurs fonctionnalités pour pouvoir avancer.

Cette difficulté nous a amenés à réfléchir à une organisation permettant un développement en parallèle, tout en garantissant la cohérence et la compatibilité des différentes classes.

**Solution envisagée :** définir collectivement les responsabilités et les méthodes principales de chaque classe avant leur implémentation, puis organiser le développement de manière à limiter les dépendances bloquantes et faciliter l'intégration progressive du code.


### Choix technique (Classe Partie) — Gestion de l'aléatoire et reproductibilité des tests

**Problématique** : Le moteur de Miniville repose notamment sur des lancers de dés aléatoires. Or, cette dimension aléatoire peut compliquer la vérification du bon fonctionnement des méthodes, puisqu'un même test peut produire des résultats différents selon les exécutions.

**Solutions envisagées** :Nous avons considéré deux approches :

random.seed() : fixer une graine pour rendre les résultats reproductibles. Cependant, cette méthode modifie l'état du générateur aléatoire global de Python.

random.Random(graine) : créer un générateur pseudo-aléatoire indépendant pour chaque instance de la classe Partie.
Choix retenu : Nous privilégions random.Random(graine), qui permet d'associer un générateur aléatoire indépendant à chaque partie, sans modifier celui utilisé globalement par Python.

**Justification** : Cette approche facilite la reproductibilité des tests et le débogage, tout en respectant les principes de la programmation orientée objet. Pour les situations précises, nous pourrons également imposer directement un résultat de dé lors des tests.


### Organisation du travail sur GitHub

Maintenant que les fichiers du projet sont organisés et partagés sur GitHub, chacun pourra apporter directement ses modifications dans les fichiers correspondant à sa partie.

Quelques règles à respecter pour faciliter le travail en groupe :

-Travailler directement sur les fichiers existants plutôt que de créer plusieurs versions d'une même classe.
-Garder une cohérence dans les noms des attributs et des méthodes.
-Prévenir les autres membres lorsqu'on souhaite modifier un élément utilisé dans plusieurs classes.
-Faire régulièrement des commits avec des messages explicites.
-Récupérer les dernières modifications avec git pull avant de commencer à travailler.
-Envoyer ses modifications sur GitHub avec git push après avoir terminé.


« L'objectif est que tout le monde travaille sur une version commune et à jour du projet. »

### Cas limite : 
un monument acheté pendant un tour est-il actif tout de suite ?
Si un joueur fait un double pendant son tour puis achète le Parc d'attractions avant la fin de ce même tour, notre code le fait rejouer, car le bloc du Parc est vérifié après l'achat. Le livret dit seulement qu'un monument construit est « maintenant actif », sans préciser s'il l'est dès ce tour ou seulement au suivant. Deux lectures sont possibles : (A) l'effet est actif immédiatement, ce que fait notre code actuel ; (B) l'effet ne compte qu'à partir du tour suivant, ce qui demanderait de noter avant l'achat si le joueur avait déjà le Parc. Nous avons gardé la lecture A, qui suit la formulation du livret


### Redondance de l'affichage en cours de tour: ###

Notre affichage comporte une incohérence connue : à chaque tour, la liste des établissements du joueur apparaît deux fois, une première fois dans le bloc « Vos établissements » affiché avant l'achat, puis dans les colonnes « Ville de … » affichées à la fin du tour. De même, après un achat, la ville du joueur est affichée, puis immédiatement reprise dans les colonnes. Enfin, le tableau des cartes disponibles est affiché aussi pour les joueurs IA, alors qu'il ne leur sert à rien.

Cette redondance vient de notre façon de travailler. Le moteur de la partie a été écrit en premier, avec des print placés directement dans la classe Partie. La classe Affichage et les colonnes côte à côte n'ont été ajoutées qu'ensuite, sans reprendre les anciens print. Elle révèle une limite de conception : une partie de la logique d'affichage se trouve dans Partie au lieu d'être centralisée dans Affichage, ce qui ne respecte pas la séparation entre le moteur de jeu et sa présentation.

Nous avons choisi de ne pas corriger ce point avant le rendu, car il n'affecte pas le déroulement des parties : les règles, les paiements et la victoire restent corrects. La correction serait simple : supprimer le bloc « Vos établissements », n'afficher le tableau des cartes qu'aux joueurs humains, et faire passer tous les affichages par Affichage.

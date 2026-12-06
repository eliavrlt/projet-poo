import re
from model.etablissement import Bleu, Vert, Rouge, Violet

COULEURS = {
    "bleu": "\033[34m",
    "vert": "\033[32m",
    "rouge": "\033[31m",
    "violet": "\033[35m",
    "monument": "\033[33m",
    "titre": "\033[1;36m",      # cyan gras
    "section": "\033[1;33m",    # jaune gras
}
FIN_COULEUR = "\033[0m"
CODES_ANSI = re.compile(r"\033\[[0-9;]*m")   # repère les codes de couleur
COULEURS_CARTES = False   # True = colorier aussi les cartes (bleu/vert/rouge/violet)

# Les dés en ASCII
# Les 3 lignes du milieu de chaque face (Chaque face est un tuple de 3 chaînes : rangée du haut, du milieu et du bas. Chaque chaîne fait exactement 7 caractères, espaces compris).
FACES_DES = {
    1: ("       ", "   o   ", "       "),
    2: ("     o ", "       ", " o     "),
    3: ("     o ", "   o   ", " o     "),
    4: (" o   o ", "       ", " o   o "),
    5: (" o   o ", "   o   ", " o   o "),
    6: (" o   o ", " o   o "," o   o ")}


class Affichage:
    
    def ligne_joueur(self, joueur, est_courant): #Renvoie une ligne de texte décrivant un joueur. est_courant : True si c'est le tour de ce joueur (il est alors marqué d'un ">"). Exemple : "> Traye | 3 pièces | Monuments : Gare"
        marque = ">" if est_courant else " "
        
        noms = []
        for monument in joueur.ville.monuments:
            if monument.construit :
                noms.append(monument.nom)
            
        if len(noms) == 0:
            monuments = "aucun"
        else:
            monuments = ", " .join(sorted(noms)) #  sorted : ordre alphabétique, pour que l'affichage soit toujours le même (un set n'a pas d'ordre, ce qui ferait échouer les tests)
        return f"{marque} {joueur.nom} | {joueur.argent} pièces | Monuments : {monuments}"
    
    def etat_joueurs(self, joueurs, indice_courant): # Renvoie le texte décrivant tous les joueurs, un par ligne. indice_courant : position, dans la liste, du joueur dont c'est le tour.
        lignes = []
        for i in range(len(joueurs)):
            est_courant = i == indice_courant
            lignes.append(self.ligne_joueur(joueurs[i], est_courant))
        return "\n".join(lignes)

    def texte_lancer(self, joueur, resultats):         # renvoie une phrase décrivant le lancer d'un joueur.
        mot = "dé" if len(resultats) == 1 else "dés"   # len(resultats) donne le nombre de dés, ce qui permet de choisir le singulier ou le pluriel
        return f"{joueur.nom} lance {len(resultats)} {mot} : {resultats} (total : {sum(resultats)})"

    def ligne_etablissements(self, joueur):
        # renvoie une ligne listant les établissements d'un joueur, avec leur nombre.
        compte = {}
        for carte in joueur.ville.etablissements: 
            if carte.nom in compte:
                compte[carte.nom] += 1 
            else:
                compte[carte.nom] = 1
        morceaux = []
        for nom in sorted(compte):
            morceaux.append(f"{nom} x{compte[nom]}")
        return "Établissements : " + ", ".join(morceaux)

    def texte_tour(self, joueur, action, montant=None, carte=None, destinataire=None) : #  action : "debut", "gain", "achat", "paiement", "rejoue" ou "victoire". Lève une ValueError si l'action est inconnue.
        if action == "debut":
            return f"C'est au tour de {joueur.nom}."
        elif action == "gain":
            mot = "pièce" if montant ==1 else "pièces"
            return f"{joueur.nom} gagne {montant} {mot}."
        elif action == "achat":
            mot = "pièce" if montant == 1 else "pièces"
            return f"{joueur.nom} achète {carte} pour {montant} {mot}."
        elif action == "paiement":
            mot = "pièce" if montant == 1 else "pièces"
            return f"{joueur.nom} paie {montant} {mot} à {destinataire.nom}."
        elif action == "rejoue":
            return f"Double ! {joueur.nom} rejoue grâce au Parc d'attractions."
        elif action == "victoire":
            return f"{joueur.nom} a construit ses 4 monuments : victoire !"
        else: 
            raise ValueError(f"Action inconnue : {action}")

    def dessin_de(self, valeur):
        """Renvoie le dessin ASCII d'un dé (5 lignes), pour une valeur de 1 à 6."""
        bord = "+-------+"
        lignes = [bord]
        for ligne in FACES_DES[valeur]:
            lignes.append(f"|{ligne}|")     # entourer "ligne" d'une barre "|" de chaque côté
        lignes.append(bord)
        return "\n".join(lignes)
        
    def dessin_des(self, resultats):        # Renvoie le dessin ASCII de plusieurs dés côte à côte. resultats : la liste des valeurs, par exemple [6, 1].
        des = []
        for valeur in resultats:
            des.append(self.dessin_de(valeur).split("\n"))
        lignes = []
        for i in range(5):                  # on assemble les lignes 0 à 4, une par une
            morceaux = []
            for de in des:
                morceaux.append(de[i])           # la ligne numéro i de ce dé
            lignes.append("  ".join(morceaux))   # deux espaces entre les dés
        return "\n".join(lignes)

    def colonnes(self, blocs):
        """Colle plusieurs blocs de texte côte à côte.
        blocs : une liste de blocs ; chaque bloc est une liste de lignes (des textes).
        """
        largeurs = [max(self.largeur_visible(ligne) for ligne in bloc) for bloc in blocs]   # largeur de chaque colonne
        hauteur = max(len(bloc) for bloc in blocs)                          # nombre de lignes du plus grand bloc

        lignes = []
        for i in range(hauteur):
            morceaux = []
            for bloc, largeur in zip(blocs, largeurs):
                texte = bloc[i] if i < len(bloc) else ""                      
                morceaux.append(texte + " " * (largeur - self.largeur_visible(texte)))
            lignes.append(" | ".join(morceaux))
        return "\n".join(lignes)

    def bloc_ville(self, joueur, suffixe=""):
        """Renvoie la ville d'un joueur sous forme de liste de lignes (en couleur)."""
        lignes = [self.titre(f"Ville de {joueur.nom}{suffixe}")]

        compteur = {}
        cartes = {}      # une carte de chaque nom, pour connaître sa couleur
        for carte in joueur.ville.etablissements:
            compteur[carte.nom] = compteur.get(carte.nom, 0) + 1
            cartes[carte.nom] = carte

        for nom, quantite in sorted(compteur.items()):
            lignes.append(self.couleur_carte(cartes[nom], f"{nom} x{quantite}"))

        for monument in joueur.ville.monuments:
            if monument.construit:
                lignes.append(self.couleur(monument.nom, "monument") if COULEURS_CARTES else monument.nom)

        return lignes

    def texte_villes(self, joueurs):
        """Les villes de plusieurs joueurs, côte à côte."""
        return self.colonnes([self.bloc_ville(j) for j in joueurs])


    def couleur(self, texte, nom_couleur):
        """Entoure le texte du code de la couleur demandée."""
        return f"{COULEURS[nom_couleur]}{texte}{FIN_COULEUR}"

    def largeur_visible(self, texte):
        """Longueur du texte sans compter les codes de couleur."""
        return len(CODES_ANSI.sub("", texte))

    def couleur_carte(self, carte, texte):
        """Colorie le texte selon la classe de la carte."""
        if not COULEURS_CARTES:
            return texte
        if isinstance(carte, Bleu):
            return self.couleur(texte, "bleu")
        if isinstance(carte, Vert):
            return self.couleur(texte, "vert")
        if isinstance(carte, Rouge):
            return self.couleur(texte, "rouge")
        if isinstance(carte, Violet):
            return self.couleur(texte, "violet")
        return texte

    def titre(self, texte):
        return self.couleur(texte, "titre")

    def section(self, texte):
        return self.couleur(texte, "section")



    def bloc_reserve(self, reserve):
        """Les établissements encore disponibles, sous forme de liste de lignes."""
        lignes = [self.section("Établissements disponibles")]
        for nom, infos in reserve._cartes.items():
            if reserve.est_disponible(nom):
                lignes.append(f"{nom} | {infos['objet'].cout} pièces | stock {infos['quantite']} | effet : {infos['objet'].effet}")
        return lignes

    def bloc_monuments(self, joueur):
        """Les monuments que le joueur n'a pas encore construits."""
        lignes = [self.section("Monuments à construire")]
        for monument in joueur.ville.monuments:
            if not monument.construit:
                lignes.append(
                    f"{monument.nom} | {monument.cout} pièces | effet : {monument.effet}"
                )
        return lignes

    def texte_choix_achat(self, reserve, joueur):
        """Établissements disponibles et monuments à construire, côte à côte."""
        return self.colonnes([self.bloc_reserve(reserve), self.bloc_monuments(joueur)])


    def afficher_evenement(self, message: str):
        """Affiche un événement qui se produit pendant la partie."""
        print(message)


    def afficher_paiement(self, payeur, beneficiaire, montant: int):
        """Affiche un paiement entre deux joueurs."""
        mot = "pièce" if montant == 1 else "pièces"
        self.afficher_evenement(
            f"{payeur.nom} paie {montant} {mot} à {beneficiaire.nom}."
        )


    def afficher_gain(self, joueur, montant: int):
        """Affiche l'argent reçu par un joueur depuis la banque."""
        if montant > 0:
            mot = "pièce" if montant == 1 else "pièces"
            self.afficher_evenement(
                f"{joueur.nom} reçoit {montant} {mot} de la banque."
            )


    def afficher_achat(self, joueur, nom_carte: str):
        """Affiche l'achat d'un établissement."""
        self.afficher_evenement(
            f"{joueur.nom} achète l'établissement : {nom_carte} !"
        )


    def afficher_construction(self, joueur, nom_monument: str):
        """Affiche la construction d'un monument."""
        self.afficher_evenement(
            f"{joueur.nom} construit le monument : {nom_monument} !"
        )


    def afficher_echange(self, joueur1, carte1, joueur2, carte2):
        """Affiche un échange de cartes entre deux joueurs."""
        self.afficher_evenement(
            f"{joueur1.nom} donne {carte1.nom} et reçoit "
            f"{carte2.nom} de {joueur2.nom}."
        )


    def afficher_tour_passe(self, joueur):
        """Affiche le joueur dont le tour est passé."""
        self.afficher_evenement(
            f"Le tour de {joueur.nom} est passé à cause de la Station-service."
        )


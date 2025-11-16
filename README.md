# Chronomètre pour le Raid

*Salut les loulou voici un rapide tuto de comment utiliser ce super chrono conçu pour le Raid*

## Installation

Il est possible qu'il vous manque la bibliothèque pour générer des fichiers excel dans ce cas :
   - Ouvrez le terminal 
   - Tapez la commande : `pip install openpyxl` ou `pip3 install openpyxl` (selon votre la version de votre outil pip)
   
   *normalement pip est installer en meme temps que python donc vous devez l'avoir sinon il faut réinstaller python...*


## Utilisation

### Lancer les chronomètres
Double-cliquez sur le fichier `Lancement_des_chronos.py` dans votre éditeur de code puis cliquez sur `Run Python File` 
*(généralement c'est la fleche verte en haut a droite)*
   - Cela ouvrira les deux chronomètres (grande et petite course)

### Préparation de la course
1. Cliquez sur le bouton "Importer dossards" (il faut juste un fichier .xlsx où il y a une colonne dossard cf `exemple.xlsx`)
2. Sélectionnez votre fichier Excel contenant la liste des dossards
   - Les dossards seront automatiquement importés *(vous aurez un message de confirmation)*

*conseil : vous pouvez inscrire les participants de la petite et grande course sur le meme excel*
*il suffit de ne pas se tromper de chrono pendant la course lorsqu'on rentre les n° de dossard*
*mais il est plus pratique de faire un excel par course si vous le pouvez*

### Au début de la course
Cliquez sur "Lancer la course" pour démarrer le chronomètre dans la fêntre de la course concernée
*(vous pouvez lancer le chono puis importez les dossards si vous etes dans l'urgence)*

### Pendant la course
Pour chaque participant :
   - Entrez le numéro de dossard dans le champ prévu
   - Cliquez sur "Temps VTT" quand le participant termine l'étape VTT
   - Cliquez sur "Temps Trail" quand le participant termine l'étape Trail
   - Les temps sont automatiquement enregistrés

*(vous aurez un message de confirmation la aussi à chaque temps enregistré)*

### Fin de la course 
*enregistrez d'abord le temps du dernier participant*
1. Cliquez sur "Fin de la course"
2. Les résultats s'afficheront automatiquement
3. Un fichier Excel avec les résultats sera créé dans le même dossier que le projet

*la aussi il y aura plein de message de confirmation*


## Astuces
- Vous pouvez modifier les temps en cliquant à nouveau sur les boutons
- Le programme vous demandera confirmation avant de modifier un temps existant
- Pour quitter le programme, cliquez sur la croix (X) de la fenêtre *(attention cela n'enregistrera pas les temps)*
- De plus le fichier `config.py` vous permet de changer la taille de la fenêtre, du text et des boutons
- J'ai mis des sécurités absolument partout pour éviter les fausses manip


## En cas de problème 
- si vous ne comprennez pas quelque chose 
- ou que vous avez une idée d'amélioration
vous pouvez me contacter sur messenger [`Paul-Antoine PA`](https://www.facebook.com/paulantoine.pari#)


## Remarque
le jour j nous avons eu un problème avec un ordi qui ne voulait pu lire les fichiers .xlsx
dans ce cas changez d'ordi et pour éviter ce problème
essayé le programme sur au moins deux ordi en amont de l'événement

*Bisou et bon courage pour le Raid !!*

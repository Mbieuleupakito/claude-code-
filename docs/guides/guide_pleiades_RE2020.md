---
title: "Réaliser une étude RE2020 dans Pléiades"
subtitle: "De la création du projet au lancement du calcul — maison individuelle"
author: "DEEP-WATT — document interne"
date: "Décembre 2026"
lang: fr
---

# Objet du document

Ce guide décrit, étape par étape, la saisie d'une étude RE2020 Énergie dans **Pléiades (Izuba énergies)**
avec le **Modeleur** : création du projet, bibliothèque, import du plan DWG, dessin, parois, menuiseries,
ponts thermiques, zonage réglementaire, systèmes, contrôles, puis lancement du calcul.

Il s'appuie sur la documentation officielle Izuba (docs.izuba.fr), sur la mallette pédagogique
« Découvrir Pléiades » (modules 1, 2, 6 et 7, avec le projet d'exemple « maison T2 ») et sur les tutoriels
vidéo d'Izuba. Les captures d'écran et icônes sont extraites de « Découvrir Pléiades » (Izuba énergies,
licence CC BY-NC-SA) ; les sources sont listées en annexe.

> Les libellés des boutons peuvent varier légèrement selon la version (Pléiades 5.2x ou Pléiades 6 à ruban).
> La logique de saisie reste la même.

**Principe général :** dans le Modeleur, on avance **onglet par onglet, de gauche à droite**, et dans l'onglet
Plan **feuille par feuille** (les feuilles sont en bas de l'écran). On ne commence pas par dessiner : on prépare
d'abord la bibliothèque et les données par défaut, ce qui évite de réaffecter des centaines de parois à la main.


![Figure 1 — déroulé d'une étude, de la préparation au calcul](img/f_deroule.png){width=16.5cm}

| Ordre | Où | Ce que l'on fait |
|---|---|---|
| 1 | Accueil Pléiades | Créer le projet, choisir les modules |
| 2 | Généralités › Bibliothèque projet | Compositions, menuiseries, ponts thermiques |
| 3 | Généralités › Données de construction | Valeurs par défaut (parois, contacts, menuiseries, ponts) |
| 4 | Plan › feuille Plan | Niveaux, fond de plan DWG, nord, échelle, dessin |
| 5 | Plan › feuille Toitures | Combles, rampants, fenêtres de toit |
| 6 | Plan › outils de paroi | Compositions ponctuelles, sens, contacts, masques |
| 7 | Plan › Portes et fenêtres | Pose et réglage des menuiseries |
| 8 | Plan › pièces | Noms, usages, logements, masques proches |
| 9 | Plan › feuille Ponts thermiques | Contrôle et correction des ponts |
| 10 | Onglet RE2020 Énergie | Projet, bâtiment, zone, groupe, systèmes |
| 11 | Plan › feuille RE2020 | Affectation des pièces aux groupes, surfaces exclues |
| 12 | 3D + contrôles | Vérification de la maquette |
| 13 | Lancer le calcul | Choix du mode, contrôle automatique, résultats |

# Repères dans l'interface

Pléiades se compose d'un **Accueil** ![](img/ic_accueil.png){height=0.5cm} qui ouvre les autres composants : la **Bibliothèque** générale,
le **Modeleur** ![](img/ic_modeleur.png){height=0.5cm} (saisie graphique et lancement des calculs), l'**Éditeur** (saisie complète),
le **BIM** (import IFC / gbXML) et **Résultats** (visualisation, rapports, RSET).

Un **projet** peut avoir plusieurs **variantes** : chaque calcul enregistre la variante avec ses résultats, et on la
recharge depuis la liste des résultats. Les éléments de bibliothèque à **pastille rouge** sont les éléments standard
(non modifiables) ; ceux à **pastille verte** sont les éléments utilisateur (modifiables).

| Icône | Nom | Usage |
|---|---|---|
| ![](img/ic_generalites.png){height=0.8cm} | Onglet Généralités | Bibliothèque projet, données de construction, horizon |
| ![](img/ic_biblio_projet.png){height=0.5cm} | Bibliothèque projet | Compositions, menuiseries, ponts, équipements |
| ![](img/ic_donnees_construction.png){height=0.5cm} | Données de construction | Valeurs affectées par défaut |
| ![](img/ic_onglet_plan.png){height=0.8cm} | Onglet Plan | Saisie graphique (feuilles en bas de l'écran) |
| ![](img/ic_feuille_plan.png){height=0.5cm} ![](img/ic_feuille_toitures.png){height=0.5cm} ![](img/ic_feuille_ponts.png){height=0.5cm} ![](img/ic_feuille_re2020.png){height=0.5cm} | Feuilles | Plan, Toitures, Ponts thermiques, RE2020 |
| ![](img/ic_gestion_niveaux.png){height=0.5cm} ![](img/ic_niveau_fleches.png){height=0.5cm} | Niveaux | Gestionnaire de niveaux, passage d'un niveau à l'autre |
| ![](img/ic_compositions.png){height=0.5cm} ![](img/ic_sens.png){height=0.5cm} ![](img/ic_portes_fenetres.png){height=0.5cm} ![](img/ic_casquette.png){height=0.5cm} | Outils de paroi | Composition, sens, portes et fenêtres, casquette |
| ![](img/ic_partie_batiment.png){height=0.5cm} ![](img/ic_usage_pieces.png){height=0.5cm} ![](img/ic_masque.png){height=0.5cm} ![](img/ic_arbre.png){height=0.5cm} | Pièces | Partie de bâtiment, usage, masque proche, arbre |
| ![](img/ic_onglet_re2020.png){height=0.9cm} | Onglet RE2020 Énergie | Arborescence Projet / Bâtiment / Zone / Groupe, systèmes |
| ![](img/ic_projet.png){height=0.5cm} ![](img/ic_batiment.png){height=0.5cm} ![](img/ic_zone.png){height=0.5cm} ![](img/ic_groupe.png){height=0.5cm} ![](img/ic_tampon.png){height=0.5cm} | Arborescence | Projet, Bâtiment, Zone, Groupe, espace tampon |
| ![](img/ic_calcul.png){height=0.8cm} ![](img/ic_re_energie.png){height=0.5cm} | Calcul | Onglet de lancement, calcul RE2020 Énergie |

# Étape 0 — Réunir les pièces du dossier

Avant d'ouvrir Pléiades, rassembler :

- **Plans** de tous les niveaux, si possible en **DWG** (accroche magnétique). À défaut, un PDF ou une image.
- **Coupes** : hauteurs sous plafond, épaisseurs de dalles, hauteur des combles, acrotères.
- **Façades** : hauteurs et allèges des menuiseries, débords de toiture, brise-soleil.
- **Plan de masse** : orientation du nord, bâtiments voisins, arbres.
- **Notice / CCTP** : composition des murs, planchers, toiture, isolants (λ, certification ACERMI),
  menuiseries (Uw, Sw, TL), systèmes (chauffage, ECS, ventilation, PV).
- **Données administratives** : adresse du chantier, commune et code postal, **date de dépôt du PC**,
  références cadastrales, maître d'ouvrage.

**Bonnes pratiques fichiers :**

- Copier les plans **en local** sur le poste. Un fond de plan importé depuis un serveur, OneDrive,
  Google Drive ou Dropbox peut figer la saisie.
- Ne pas travailler les projets ni la bibliothèque directement sur un serveur partagé (risque de perte de
  données, selon Izuba).

# Étape 1 — Créer le projet

1. Ouvrir **Pléiades › Accueil** ![](img/ic_accueil.png){height=0.5cm}, section **Modeleur** ![](img/ic_modeleur.png){height=0.5cm}, puis **Nouveau projet**.
2. Dans la fenêtre d'informations : saisir le **nom du projet** et le **nom de la variante**
   (par exemple « Base PC » ; les variantes suivantes permettront de comparer des solutions).
3. **Modules à afficher** : ne cocher que ce qui sert. Pour une maison individuelle :
   **RE2020 Énergie** et **RE2020 ACV**. Décocher STD, RT existant, DPE, AMAPOLA, dimensionnements si
   on ne les utilise pas : l'interface est beaucoup plus lisible et on ne mélange pas les saisies.
   Les modules peuvent être réaffichés à tout moment (bouton « Définir les informations du projet »).
4. Renseigner les **données administratives** (opération, bureau d'études) : elles alimentent les rapports.
5. **Fichier › Enregistrer sous** dès le début, puis régulièrement.

![Figure 2 — fenêtre « Informations sur le projet » : nom, variante et modules affichés (source : Izuba énergies, « Découvrir Pléiades »)](img/f_infos_projet.png){width=9cm}


# Étape 2 — Préparer la bibliothèque projet

Onglet **Généralités** ![](img/ic_generalites.png){height=0.5cm} › **Bibliothèque projet** ![](img/ic_biblio_projet.png){height=0.5cm}. La **bibliothèque générale** est commune à tous les projets ;
la **bibliothèque projet** contient les objets du projet en cours. Prendre un objet dans la bibliothèque
générale en fait une copie dans la bibliothèque projet : le modifier ensuite ne change que le projet.
Le bouton **Remplacer** substitue un élément par un autre dans tout le projet (avec un filtre par orientation,
étage, zone…), et **Purger** retire les éléments inutilisés.

![Figure 3 — rubriques de la bibliothèque projet (source : Izuba énergies, « Découvrir Pléiades »)](img/f_biblio_menu.png){width=4cm}


## 2.1 Compositions de parois

1. Cliquer sur **Nouveau** et nommer la composition (par exemple « Mur ext. parpaing 20 + doublage 12 »).
2. Indiquer si c'est un **mur lourd** ou une **cloison légère**. Ce choix conditionne les ponts thermiques
   (pas de pont thermique de refend sur une cloison légère). Sur le plan, une cloison légère apparaît en blanc,
   un mur lourd en gris.
3. Ouvrir **Afficher les matériaux** et glisser les couches **de l'extérieur vers l'intérieur**.
   - Un **élément** a une résistance fixée pour une épaisseur donnée (bloc béton, lame d'air, plaque de plâtre).
   - Un **matériau** a une épaisseur modifiable (isolant) : on règle l'épaisseur dans la composition.
   - Utiliser le **filtre** (recherche sur le nom et sur les dossiers) plutôt que l'arborescence.
4. Vérifier l'**U** calculé, puis l'onglet **Données RT** si nécessaire (ponts thermiques intégrés :
   ossatures, rails, fixations, avec entraxe ou densité).
5. Pour une variante proche : clic droit › **Dupliquer**, puis éditer.
6. Une composition réutilisable peut être **exportée vers la bibliothèque générale** (clic droit › Exporter).

**À surveiller :**

- Isolant **non certifié** : appliquer la majoration de λ (+15 %) prévue par les règles Th-U.
- Créer au minimum : mur extérieur, mur sur local non chauffé (garage), refend lourd, cloison légère,
  plancher bas, plancher intermédiaire, plafond sous combles ou toiture-terrasse, couverture si comble dessiné.
- Vérifier aussi l'onglet **Données RT/RE** ![](img/ic_donnees_rtre.png){height=0.5cm} (données RSET) et l'onglet **ACV** ![](img/ic_acv.png){height=0.5cm}
  (fiche environnementale associée) de chaque composition, fenêtre, porte et protection.

Exemple du projet « Découvrir Pléiades » (maison T2) : voir l'annexe B.

## 2.2 Menuiseries

1. **Importer depuis la bibliothèque** une fenêtre proche, puis l'éditer.
2. Une fenêtre est définie par son **Uw**, son **facteur solaire Sw** (avec et sans protection, été et hiver)
   et sa **transmission lumineuse TL**. Trois modes de saisie :
   - **valeurs connues** : Uw, Sw et TL du fabricant (cas courant avec un avis technique ou une fiche produit) ;
   - **valeurs calculées** : à partir du cadre (Uf, % de clair) et du vitrage (Ug, g) ;
   - **mode dessiné** : dessin réel du châssis, recalculé selon les dimensions posées dans le projet.
3. Hors mode dessiné, les caractéristiques saisies ne valent que pour la taille saisie : créer une menuiserie
   par dimension réellement utilisée ou passer en mode dessiné.

![Figure 4 — fiche d'une fenêtre : dimensions, Uw, Sw/TL sans et avec protection, ouverture (source : Izuba énergies, « Découvrir Pléiades »)](img/f_menuiserie.png){width=11cm}

4. Créer aussi les **portes** (porte d'entrée, porte de garage, porte vers local non chauffé),
   les **protections** (volets, brise-soleil orientables) et les **modes d'ouverture** utilisés par la RE2020.

## 2.3 Ponts thermiques

Trois familles :

- **Ponts thermiques intégrés** : dans les compositions (rails, ossatures, fixations).
- **Ponts thermiques de liaison** (structurels) : plancher bas, plancher intermédiaire, toiture, refends, angles.
- **Ponts thermiques de menuiserie** : appui, tableau, linteau, seuil.

Il n'y a pas de bouton « Nouveau » : on **importe depuis la bibliothèque générale**, qui contient les catalogues
officiels (règles Th-Bât fascicule 5, Th-Bât simplifié, construction bois, paille…). Le catalogue Th-Bât détaillé
donne des valeurs plus fines (et souvent plus faibles) que le catalogue simplifié.

Pour un **rupteur sous avis technique** ou un calcul spécifique (Conducteö…), créer un pont **personnalisable**
dans la bibliothèque générale en précisant son type (plancher bas / mur, plancher intermédiaire / mur…),
puis l'importer dans le projet. Indiquer la référence de l'avis technique.

# Étape 3 — Données de construction par défaut

Onglet **Généralités** › **Données de construction** ![](img/ic_donnees_construction.png){height=0.5cm}. Le Modeleur reconnaît automatiquement le type de chaque paroi
(mur extérieur, plancher bas, plancher intermédiaire…) et lui applique la valeur par défaut. **Mettre par défaut
les compositions les plus présentes** sur le projet : il restera peu de parois à corriger à la main.

1. **Compositions par défaut** :
   - murs extérieurs ;
   - plancher intermédiaire (aussi utilisé si le contact est mitoyen) ;
   - plancher bas sur extérieur (porte-à-faux) ;
   - plancher bas sur vide sanitaire ou sol ;
   - toiture / plancher haut ;
   - parois internes (en général la cloison légère).
2. **Contacts par défaut** :
   - plancher bas : **vide sanitaire** ou **sol** (terre-plein), avec la **conductivité du sol**
     (bouton « Valeurs proposées ») ;
   - toiture : **comble ventilé** ou **extérieur**. Avec « plafond sous combles perdus » + contact « comble »,
     il n'est **pas nécessaire de dessiner le comble** : il est pris en compte forfaitairement.
3. **États de surface** (couleur extérieure, absorptivité solaire, réflexion intérieure) : les valeurs proposées
   conviennent en général.
4. **Menuiseries par défaut** : fenêtre et porte les plus courantes, avec leurs dimensions par défaut
   (hauteur, largeur, **allège**, **retrait** par rapport au nu extérieur).
5. **Ponts thermiques par défaut** : plancher bas, plancher intermédiaire, plancher haut, refend, angle sortant,
   angle rentrant, appui, tableau, linteau, seuil.
6. **Météo / situation** : département (et zone littorale si à moins de 10 km de la mer) pour le calcul
   réglementaire. Ces données se retrouvent au niveau **Projet** de l'onglet RE2020 (étape 10).

# Étape 4 — Niveaux, fond de plan, nord et échelle

## 4.1 Gestionnaire de niveaux

Onglet **Plan** ![](img/ic_onglet_plan.png){height=0.5cm}, feuille **Plan** ![](img/ic_feuille_plan.png){height=0.5cm}, bouton **Gestionnaire de niveaux** ![](img/ic_gestion_niveaux.png){height=0.5cm} :

- créer, dupliquer, renommer (RDC, R+1, Combles…) ;
- saisir la **hauteur sous dalle** de chaque niveau (hauteur intérieure entre dalle inférieure et dalle
  supérieure, lue sur la coupe) ;
- cocher **Sous-sol** pour un niveau enterré (parois en contact avec le sol) ;
- contrôler le **tableau des dalles** (épaisseurs et altimétries).


![Figure 5 — coupe du projet d'exemple : hauteurs à reporter dans le gestionnaire de niveaux (source : Izuba énergies, « Découvrir Pléiades »)](img/f_coupe.png){width=10cm}

Navigation : flèches du ruban, touches **F4 / F5** ou **Ctrl + / Ctrl −**. Commencer à dessiner dans un niveau
vide suffit à le créer.

## 4.2 Importer le fond de plan

Section **Fond de plan › Importer un fond de plan** :

- **DWG / DXF** : choisir la présentation **Model** (sinon pas d'accroche magnétique), ne garder visibles que les
  **calques utiles** (murs, cotes, menuiseries) et régler la **transparence** (garder un fond assez pâle pour bien
  voir son propre tracé).
- **PDF** : choisir la page, une résolution de **150 DPI** (jusqu'à 300 pour un grand format) et la transparence.
  Pas d'accroche magnétique sur un PDF ou une image.
- Si rien n'apparaît : bouton « **Si vous ne voyez rien, cliquez ici pour essayer de corriger** » (points très
  éloignés dans le DWG qui faussent le centrage).

**DWG qui ne s'importe pas** (« version non supportée », dessin décalé, pas d'accroche) :

1. vérifier qu'il est en local ;
2. le réenregistrer en **DWG 2007** (AutoCAD ou DWG TrueView, gratuit), ou le copier-coller dans un DWG vierge
   enregistré en version 2007 ;
3. dans AutoCAD, **Décomposer** plusieurs fois les blocs et polylignes ;
4. en dernier recours, convertir en image (on perd l'accroche magnétique).


![Figure 6 — fond de plan DWG du projet d'exemple (menuiseries posées à 0,20 m du nu extérieur) (source : Izuba énergies, « Découvrir Pléiades »)](img/f_plan_dwg.png){width=10cm}

Pour les **étages**, utiliser **Ajuster le fond de plan** pour recaler chaque niveau sur le précédent
(déplacement à la souris, échelles X et Y). L'option « afficher un autre niveau en fond » aide au calage.

## 4.3 Orientation et échelle

1. **Nord** : section **Environnement › Orientation**. Faire correspondre la flèche du nord à celle du plan
   de masse. Une erreur de nord fausse toutes les orientations de baies (Bbio, confort d'été).
2. **Échelle** : tracer une ligne sur une **cote connue** (par exemple une façade cotée 8,80 m) et comparer la
   longueur affichée. Si elle diffère, ouvrir **Définir les caractéristiques d'une paroi › Géométrie**, saisir
   la vraie longueur et accepter la mise à l'échelle du tracé. Effacer ensuite la ligne d'essai.
3. Importer et caler le fond de plan **avant** de dessiner : on ne peut pas dessiner puis importer et recaler
   le fond ensuite.

# Étape 5 — Dessiner le bâtiment

## 5.1 Outils et raccourcis

| Action | Comment |
|---|---|
| Ligne / point | Outil « Points et lignes » : clic gauche, clic gauche ; clic droit pour lâcher l'accroche |
| Ligne continue | Outil « Lignes continues » : série de clics, clic droit pour lever le crayon |
| Rectangle | Outil « Rectangles » : cliquer-glisser |
| Longueur imposée | Taper la longueur au clavier puis Entrée pendant le tracé |
| Tracé horizontal / vertical | Maintenir **Maj** ; ou mode tracé droit **F8** (Ctrl+F8 selon version) |
| Tracé par pas de 5° | **F9** |
| Accroche magnétique DWG | **F3** (activer / désactiver) ; **Alt** maintenu = désactivée temporairement |
| Accroche au milieu d'un segment DWG | Maintenir **Ctrl** |
| Copier / coller à l'aplomb (autre niveau) | **Ctrl + C**, changer de niveau, **Ctrl + V** |
| Coller à un autre endroit | **Ctrl + Alt + V** |
| Recentrer la vue | Double-clic molette |
| Sélection | **Échap** ; points sélectionnés en bleu clair |
| Effacer | Outil gomme, ou sélection + **Suppr** |

## 5.2 Méthode de tracé

1. **Murs extérieurs** : tracer le contour **au nu intérieur** des murs. Par défaut, le trait d'un mur extérieur
   est côté intérieur et l'épaisseur est reportée vers l'extérieur (réglable avec l'outil **Axe des murs**).
   Les surfaces de plancher dépendent de ce positionnement.
2. **Parois intérieures** : tracer **à l'axe** (le trait est au milieu de la cloison). Avec un DWG, la combinaison
   **F3 + Ctrl** (milieu de segment) + **Maj** (tracé droit) donne des cotes exactes.
3. **Fermer chaque pièce** : le Modeleur ne gère que des surfaces fermées. Effacer tous les points et bouts de
   segments en **rouge**. La barre d'état doit afficher **« Plan analysé »** ; « Erreur : Plan non analysé »
   signale un contour ouvert, des segments croisés ou un point isolé.
4. Supprimer les **points inutiles** (bouton gomme du ruban) : points alignés qui ne séparent pas deux parois
   différentes.
5. **Étages** : copier le contour du RDC (**Recopier le périmètre** dans le gestionnaire de niveaux, ou
   Ctrl + C / Ctrl + V) puis l'adapter au plan de l'étage.
6. **Courbes** : outil à utiliser avec modération (il crée beaucoup de petites parois).
7. Ordre conseillé par Izuba : **d'abord l'enveloppe, puis les parois intérieures**, puis les portes et
   fenêtres ![](img/ic_portes_fenetres.png){height=0.5cm}, la vérification des hauteurs ![](img/ic_gestion_niveaux.png){height=0.5cm} et les casquettes ![](img/ic_casquette.png){height=0.5cm}
   (débords de toiture).

## 5.3 Cas particuliers

- **Cuisine ouverte sur séjour, trémie, mezzanine** : outil **Parois et planchers ouverts**.
  - « Séparateur de plancher / plancher ouvert » : une seule pièce, un seul nom.
  - « Séparateur de pièce / plancher ouvert » : deux pièces nommées séparément mais sans paroi thermique.
  - Pour une ouverture partielle, ajouter deux points sur la paroi et n'ouvrir que le tronçon central.
  - **Attention** : entre deux pièces de zones différentes, une paroi ouverte supprime tout échange thermique.
- **Escalier et trémie** : ouvrir le plancher de la pièce supérieure au droit de la trémie.
- **Local ouvert sur l'extérieur** (abri vélo, préau) : ne pas le dessiner comme une pièce avec une paroi ouverte.
  Thermiquement c'est l'extérieur : ne pas modéliser la pièce, le mur voisin est en contact avec l'extérieur.
- **Paroi semi-enterrée** : ajouter un point de construction à la hauteur enterrée et donner le contact
  « sol » à la partie basse. Ce qui compte est la bonne surface en contact avec le sol et avec l'extérieur.
- **Demi-niveaux** : gérer les hauteurs de niveau et les toitures en conséquence (voir étape 6).

# Étape 6 — Toitures et combles

**Cas simple (combles perdus)** : avec la composition « plafond sous combles » et le contact « comble » par défaut
(étape 3), il n'y a rien à dessiner.

Limite : en simulation dynamique, ce comble forfaitaire est à la température extérieure (son échauffement
d'été n'est pas modélisé).

**Comble dessiné, rampants, combles aménagés** :

1. Créer un niveau au-dessus (**Recopier le périmètre** du niveau courant), le renommer « Combles ».
2. Supprimer les menuiseries recopiées (outil Portes et fenêtres : clic droit), les points inutiles et les débords
   recopiés.
3. Passer en **mode Toiture** (feuille **Toitures** ![](img/ic_feuille_toitures.png){height=0.5cm}), en se plaçant au niveau du comble
   avec les flèches ![](img/ic_niveau_fleches.png){height=0.6cm}. Le périmètre du niveau s'affiche.
4. Dessiner les **faîtages et arêtes** avec les outils de tracé ; chaque pan reçoit des points A, B, C…
5. Pour chaque pan : « Cette face est une toiture inclinée extérieure » ![](img/ic_toiture_inclinee.png){height=0.5cm}, puis donner la
   hauteur de **trois points non alignés**. Régler les **altimétries** : soit dans **Définir les caractéristiques d'une paroi** (pan incliné, hauteurs
   des points), soit avec l'outil **Modifier la hauteur des points** (sélectionner les points, saisir la hauteur
   par rapport au plancher du niveau, par exemple −2,50 m à l'égout).
6. Affecter les bonnes **compositions** : couverture sur les pans, plafond isolé sur le plancher du comble.
7. Corriger les **contacts** : la couverture donne sur l'**extérieur**, plus sur un comble.
8. **Fenêtres de toit et verrières** : à saisir dans la **feuille Toitures**, pas avec l'outil Portes et fenêtres.
9. RE2020 : la **surface de combles de hauteur < 1,80 m** est calculée automatiquement à partir des pentes
   (bouton « Définir les surfaces de combles » dans la feuille RE2020). Elle corrige la SHAB.

Vérifier avec le **plan de repérage** des toitures (code couleur par composition).

# Étape 7 — Affecter les parois

Toutes les parois ont reçu une composition par défaut. Corriger ce qui diffère :

1. **Changer la composition des parois** ![](img/ic_compositions.png){height=0.5cm} (palette) : choisir une composition dans la liste ; les parois qui
   l'utilisent s'affichent en **rouge** (murs) ou **fluo** (planchers). Cliquer sur les parois à modifier
   (mur sur garage, refend lourd, mur non isolé…). La « petite main » (Définir les caractéristiques d'une paroi)
   permet de vérifier une paroi.
2. **Sens des compositions** : outil **Définir le sens de la composition** ![](img/ic_sens.png){height=0.5cm}. Indispensable pour les parois
   dissymétriques entre deux pièces (mur entre logement et garage : l'isolant doit être côté chauffé).
   Un clic inverse le sens.
3. **Contacts** : outil **Changer le contact** pour une pièce ou une paroi particulière (garage sur terre-plein
   alors que la maison est sur vide sanitaire, paroi enterrée, mitoyenneté). Changer la composition en cohérence.
4. **États de surface** : clic gauche ou droit selon la face (intérieure, extérieure, plafond, plancher).
5. **Masques intégrés** : débords de toiture, balcons, joues.
   - **Par paroi** : profondeur du débord (par exemple 0,40 m), appliqué à toutes les fenêtres de la paroi.
   - **Par menuiserie** : débord ou **brise-soleil fixe** propre à une baie.
6. **Plan de repérage** : vue d'ensemble des compositions par code couleur, sur le plan et en toiture.

# Étape 8 — Menuiseries

Outil **Portes et fenêtres** ![](img/ic_portes_fenetres.png){height=0.5cm} :

1. Choisir **Fenêtre par défaut**, **Porte par défaut** ou **Sélection** (bibliothèque projet ou générale).
2. Dimensions **toujours en cotes tableau** : saisie exacte (hauteur × largeur), en % de la paroi, ou
   « Entièrement vitré » (pignon vitré).
3. **Allège** : distance entre le plancher du niveau et le bas de la menuiserie (0 pour une porte-fenêtre).
4. **Retrait** : distance entre le vitrage et le nu extérieur (sert au masque intégré) ; **−1 = nu intérieur**.
   Le coffre de volet roulant se règle dans l'onglet Géométrie de la menuiserie (au-dessus ou dans le linteau).

![Figure 7 — onglet Géométrie : hauteur, largeur, coffre (source : Izuba énergies, « Découvrir Pléiades »)](img/f_menuiserie_retrait.png){width=10cm}

5. Survoler la paroi : la position s'affiche en rouge avec les distances aux extrémités ; **clic gauche** pour poser.
6. Modifier : clic gauche sur la menuiserie. Déplacer : cliquer-glisser. Supprimer : **clic droit** (un clic droit
   sur une sélection de parois supprime toutes leurs menuiseries).
7. **Modifier un lot** : dans le tableau de la palette, changer composition, hauteur, largeur, retrait ou allège
   de toutes les menuiseries identiques (tous niveaux).
8. **Ponts thermiques de menuiserie** : affectés automatiquement avec les valeurs par défaut ; modifiables par
   menuiserie ou par lot. Nuls par défaut sur les menuiseries intérieures (forcer une valeur pour une porte vers
   un local non chauffé).
9. **Informations RE2020** de la baie : exposition au bruit (BR), local de sommeil, occupation passagère.

**Cas particuliers :**

- **Baie double hauteur** : la saisir au niveau inférieur, vérifier que le plancher de la pièce supérieure est
  ouvert et que la paroi du dessus peut porter l'ouverture ; contrôler en 3D.
- **Menuiserie coupée par un point de construction** (en rouge, message en 3D) : supprimer le point, décaler la
  menuiserie ou la couper en deux (et retirer alors un pont thermique de tableau).
- **Double fenêtre** : cocher « double-fenêtre » ; menuiseries en mode calculé ; l'une des deux en simple vitrage.
- **Mur-rideau** : découper par étage (sauf plancher ouvert).

Contrôle rapide : en maison individuelle, la surface totale des baies (en tableau) doit être **au moins 1/6 de la
surface de référence** (article 23 de l'arrêté RE2020), sauf justification par le calcul d'autonomie en lumière
naturelle.

# Étape 9 — Pièces, logements et environnement

1. **Nommer les pièces** (palette du cube jaune, noms proposés) : indispensable pour relire les résultats.
2. **Usages des pièces** ![](img/ic_usage_pieces.png){height=0.5cm} (séjour, cuisine, chambre, salle de bains, WC, circulation…) : ils permettent au logiciel
   de reconnaître le type de logement (T3, T4…) et de **proposer les débits de ventilation réglementaires**.
3. **Parties de bâtiment** ![](img/ic_partie_batiment.png){height=0.5cm} (cube rouge) : un logement en maison individuelle ; laisser le garage hors logement.
4. **Pièces spéciales** : définir une pièce comme **masque proche** ![](img/ic_masque.png){height=0.5cm} (bâtiment voisin, donner sa hauteur) ou comme
   **extérieur**. Un masque proche ne doit pas toucher le bâtiment (sinon utiliser un contact).
5. **Environnement** : arbres ![](img/ic_arbre.png){height=0.5cm}, masques lointains (feuille **Horizon** ![](img/ic_horizon.png){height=0.5cm}, à saisir si le relief
   dépasse environ 10° d'élévation ; calcul automatique avec le module Carnaval), import **OpenStreetMap** (bâtiments
   voisins, routes). Les routes classées servent au **calcul automatique de l'exposition au bruit** (BR) des baies.
6. **Hauteur de faux plafond** par pièce si besoin.

![Figure 8 — pièces nommées par leur usage (logement, garage hors partie de bâtiment) (source : Izuba énergies, « Découvrir Pléiades »)](img/f_pieces.png){width=9cm}


# Étape 10 — Ponts thermiques (feuille Ponts thermiques)

Feuille **Ponts thermiques** ![](img/ic_feuille_ponts.png){height=0.5cm} de l'onglet Plan.

1. Commencer par **afficher** (sans modifier) les ponts : mur/mur (angles), refend/mur, haut de mur, bas de mur.
   Les ponts **par défaut** sont en gris/blanc, les ponts **forcés** en vert.
2. Traiter d'abord les **ponts verticaux** ![](img/ic_liaison_v1.png){height=0.5cm} ![](img/ic_liaison_v2.png){height=0.5cm} (angles, refends), puis les **horizontaux**
   ![](img/ic_liaison_h1.png){height=0.5cm} ![](img/ic_liaison_h2.png){height=0.5cm} (planchers bas, intermédiaires, hauts).
3. Pour corriger : ouvrir la palette « Modifier les ponts thermiques… », choisir le pont dans la bibliothèque,
   cliquer sur la liaison et **indiquer la pièce chauffée** (ou non chauffée selon la palette).

![Figure 9 — refend en contact avec un local non chauffé : deux ψ distincts selon la pièce choisie (source : Izuba énergies, « Découvrir Pléiades »)](img/f_psi_refend.png){width=4.5cm}

4. **Effacer** les ponts sans objet : liaison entre deux locaux non chauffés, comble perdu / extérieur, cloison légère.
5. **Porte-à-faux, balcons, changement de façade** : appliquer les deux parties (haut du mur inférieur et bas du
   mur supérieur).
6. **Poutres** : outil de création de poutre + pont thermique linéique dédié.
7. Contrôler les exigences RE2020 (vérifiées au calcul) : **ratio de transmission thermique linéique moyen
   ≤ 0,33 W/(m²Sref·K)** et **ψ des liaisons planchers intermédiaires / murs extérieurs ≤ 0,60 W/(m·K)**.
   Pour une valeur sous avis technique (rupteur), saisir la valeur de l'avis et garder la référence au dossier.

Si le zonage RE2020 (local non chauffé, garage) est saisi avant cette étape, le logiciel place mieux les ponts
par défaut : il est utile de faire l'étape 11 avant la vérification fine des ponts.

# Étape 11 — Zonage et données RE2020 (onglet RE2020 Énergie)

Onglet **RE2020 Énergie** ![](img/ic_onglet_re2020.png){height=0.5cm} pour l'arborescence, et feuille **RE2020** ![](img/ic_feuille_re2020.png){height=0.5cm} de
l'onglet Plan pour affecter les pièces.

## 11.1 Structure

Le calcul réglementaire a **trois niveaux** (règles Th-BCE) :

- **Bâtiment** ![](img/ic_batiment.png){height=0.5cm} : niveau où s'appliquent les exigences (Bbio, Cep, Cep,nr, DH, Ic énergie).
- **Zone** ![](img/ic_zone.png){height=0.5cm} : locaux ayant le même usage et les mêmes scénarios (maison individuelle : une seule zone).
- **Groupe** ![](img/ic_groupe.png){height=0.5cm} : niveau où sont calculés besoins et températures. On ne crée plusieurs groupes que si une partie est
  climatisée et l'autre non, ou avec un équipement qui produit chaud et froid simultanément.
- **Espaces tampons** ![](img/ic_tampon.png){height=0.5cm} (non solarisés : garage, cellier, combles non isolés ; solarisés : véranda) : définis au
  niveau du bâtiment, caractérisés par un coefficient **b** (règles Th-U). Une pièce sans émetteur n'est pas
  pour autant un espace tampon. Depuis la RE2020, le caractère **traversant** se saisit au niveau de la **zone**.

![Figure 10 — arborescence : bâtiment, logement et ses pièces, espaces tampons Garage et Combles (source : Izuba énergies, « Découvrir Pléiades »)](img/f_arborescence.png){width=5.5cm}


## 11.2 Niveau Projet ![](img/ic_projet.png){height=0.5cm}

- **Adresse** (recherche dans la Base Adresse Nationale), **département**, **altitude** (valeur réelle du terrain),
  zone littorale (≤ 10 km de la mer).
- **Données administratives** pour le RSET : n° de PC au format codifié
  (PC + département sur 3 chiffres + commune sur 3 chiffres + année sur 2 chiffres + dossier sur 5 caractères),
  ou case « en cours » (le PDF réglementaire n'est alors pas disponible) ; référence cadastrale sur 9 caractères
  (compléter par des zéros : A 888 devient 000 0A 0888).

![Figure 11 — niveau Projet : département et altitude (source : Izuba énergies, « Découvrir Pléiades »)](img/f_meteo.png){width=14cm}


## 11.3 Niveaux Bâtiment, Zone, Groupe

- **Bâtiment** : usage (maison individuelle), informations RSET, **date de dépôt du PC** (elle fixe les seuils
  applicables).
- **Zone** : usage, nombre de logements et informations complémentaires demandées (occupants, surface de façade
  disponible).
- **Groupe** :
  - **débits de ventilation** pour le Bbio : débits hygiéniques réglementaires (calculette, ou proposition depuis
    les usages des pièces). Ne jamais les sous-estimer ;
  - **perméabilité à l'air Q4Pa-surf** : **0,60 m³/(h·m²)** maximum en maison individuelle (valeur
    réglementaire, à justifier par la mesure en fin de chantier si on vise mieux) ;
  - **exposition au bruit** du groupe (BR1, BR2, BR3) : calculée à partir des baies ;
  - **climatisé ou non** et catégorie (CE1 en règle générale pour une maison) ;
  - **inertie** ;
  - **géométrie** : SHAB, volume, différence de hauteur des baies, surface de combles < 1,80 m. Ces valeurs sont
    **calculées automatiquement** depuis la maquette ; les vérifier, ne pas les écraser sans raison.

## 11.4 Feuille RE2020 du plan

Dans l'onglet Plan, feuille **RE2020 / RT2012 / RT ex** :

1. **Attribuer les zones** avec la palette de zonage ![](img/ic_palette_zonage.png){height=0.5cm} : sélectionner le groupe (ou l'espace tampon) dans la liste puis cliquer sur les pièces
   (ou tracer un cadre). La pièce affectée passe en jaune.
2. **Type de local** : locaux de sommeil ![](img/ic_sommeil.png){height=0.5cm} (chambres), occupation passagère ![](img/ic_passagere.png){height=0.5cm} (séjour < 30 min :
   WC, salle de bains, entrée), circulation commune.
3. **Pièces exclues / surfaces à exclure** de la SHAB : trémies d'escalier et d'ascenseur, gaines, parties de
   hauteur < 1,80 m. Les espaces tampons sont exclus automatiquement : ne pas les exclure une seconde fois.
4. **Éclairage artificiel** ![](img/ic_eclairage.png){height=0.5cm} (en logement, l'interrupteur manuel est conservé).
5. **Autonomie en lumière naturelle** : calcul qui permet de déroger à la règle du 1/6 de baies.


![Figure 12 — feuille RE2020 : pièces affectées au groupe (vert) et à l'espace tampon Garage (rouge) (source : Izuba énergies, « Découvrir Pléiades »)](img/f_zonage.png){width=15cm}

Une pièce oubliée apparaît dans « Pièces non zonées » de l'arborescence : la glisser dans le bon groupe ou
espace tampon.

# Étape 12 — Systèmes

Toujours dans l'onglet RE2020 Énergie, décrire les équipements à partir de la bibliothèque (fiches fabricant
ou valeurs certifiées) :

- **Génération** (PAC, chaudière, effet Joule…) avec ses performances et sa régulation ;
- **Émetteurs** (plancher chauffant, radiateurs, ventilo-convecteurs) et **distribution** ;
- **ECS** : générateur, ballon (emplacement dans ou hors volume chauffé), distribution ;
- **Ventilation** : caisson (simple ou double flux), bouches, débits. Ne pas dupliquer une bouche entre deux
  assemblages ; ne pas descendre sous les débits réglementaires ;
- **Refroidissement** si le groupe est climatisé ;
- **Photovoltaïque**, éclairage, auxiliaires, ascenseurs le cas échéant.

**Où se saisit chaque équipement** (arborescence RE2020) :

| Niveau | Équipements |
|---|---|
| Bâtiment | Génération (chaudière, PAC…) : « génération simplifiée » puis générateur pris en bibliothèque |
| Zone | Caisson de ventilation (il peut desservir plusieurs groupes) |
| Groupe | Émetteurs de chauffage et d'ECS, reliés à la génération ; assemblage de ventilation (entrées d'air et bouches, selon l'avis technique et la typologie du logement) |

Les générateurs se créent dans la bibliothèque projet (rubrique Chauffage, ECS, Climatisation) ou s'importent
depuis la base **EDIBATEC** (caractéristiques fabricant). Pour la ventilation, les modules d'import des
fabricants (par exemple **Selector Powair ALDES**) remplissent l'assemblage et le caisson à partir de l'avis
technique.

![Figure 13 — émetteur de chauffage (radiateur à eau chaude thermostatique) en bibliothèque projet (source : Izuba énergies, « Découvrir Pléiades »)](img/f_emetteur.png){width=11cm}

![Figure 14 — émetteur au niveau du groupe : génération reliée, réseau de distribution, régulation (source : Izuba énergies, « Découvrir Pléiades »)](img/f_emetteur_reseau.png){width=11cm}

Le Bbio seul (dépôt de PC) ne nécessite pas les systèmes. Le mode **« Th-DB Systèmes fictifs »** permet aussi
d'éditer l'attestation de dépôt de PC sans les connaître.

# Étape 13 — Contrôles avant calcul

À vérifier point par point avant chaque calcul :

- Barre d'état : **« Plan analysé »** à tous les niveaux.
- **3D** : vérifier chaque niveau (masquer la toiture), les menuiseries, les débords, les masques, les couleurs
  de parois.
- **Nord** et **échelle** corrects (une cote connue est juste).
- **Hauteurs sous dalle** conformes à la coupe.
- **Plan de repérage** : compositions, sens des compositions dissymétriques, contacts (vide sanitaire, sol,
  comble, extérieur, local non chauffé).
- **Menuiseries** : dimensions en tableau, allèges, Uw, Sw et TL cohérents (un Sw de 0,08 est aberrant pour
  un vitrage clair), protections solaires.
- **Baies ≥ 1/6 de la Sref**.
- **Ponts thermiques** affectés, pas de doublon, valeurs sous avis technique référencées.
- **SHAB** et **volume** cohérents avec les plans ; pièces exclues correctes ; espaces tampons bien zonés.
- **Projet** : département, **altitude réelle**, adresse, date de PC.
- **Isolants non certifiés** : majoration de λ appliquée.
- **Q4Pa-surf**, débits de ventilation, systèmes complets.

# Étape 14 — Lancer le calcul

1. Onglet **Calcul** ![](img/ic_calcul.png){height=0.5cm}, bouton **RE Énergie** ![](img/ic_re_energie.png){height=0.5cm} puis **Lancer le calcul à partir du projet**.
![Figure 15 — bouton de lancement (source : Izuba énergies, « Découvrir Pléiades »)](img/f_lancer.png){width=6cm}

2. Choisir le **mode** :

| Mode | Contenu |
|---|---|
| Th-B | Bbio seul |
| Th-D | Degrés-heures d'inconfort (DH) |
| Th-DC | DH puis consommations (Cep, Cep,nr, Ic énergie) |
| Th-DBC | DH, Bbio et consommations : **calcul complet** |
| Th-DB systèmes fictifs | Attestation de dépôt de PC sans les systèmes |

3. **Options** :
   - les options d'accélération servent aux essais rapides ;
   - « **Utiliser le modèle simplifié de pont thermique** » : plus rapide mais **défavorable** pour les résultats ;
   - « Calcul Bbio avec émetteurs fictifs » : pour obtenir le PDF réglementaire d'un Bbio seul.
4. Renseigner le **nom de la variante** et un commentaire (par exemple « V2 – rupteurs + Uw 1,0 »).
5. **Version du moteur** : la dernière version disponible (sauf cas prévus par la FAQ Izuba).
6. Le calcul tourne en tâche de fond. Lire les **messages de contrôle** :
   - **vert** : information ;
   - **orange** : avertissement, le calcul continue mais il y a probablement une erreur de saisie ;
   - **rouge** : erreur, le calcul s'arrête ;
   - **bleu** : la fiche RSET ne sera pas disponible.
7. Les résultats s'ouvrent dans **Pléiades Résultats** : synthèse (Bbio, Cep, Cep,nr, DH, Ic énergie avec les
   seuils), détail des consommations et des déperditions, **RSET**. Une variante peut être rouverte avec le
   Modeleur (clic droit › Ouvrir avec le Modeleur).
8. **Étude de sensibilité** : relance le calcul en faisant varier un paramètre à la fois, pour voir ce qui pèse le
   plus. Plus long, mais utile pour trouver une erreur ou le bon levier.

![Figure 16 — synthèse des résultats : Bbio, Cep, Cep,nr, DH, Ic avec les maximums et les articles vérifiés (source : Izuba énergies, « Découvrir Pléiades »)](img/f_resultats.png){width=15cm}

**Analyser** : l'onglet **Déperditions statiques** ![](img/ic_deperditions.png){height=0.7cm} donne la répartition des déperditions par poste ;
un clic sur le Cep affiche sa décomposition par usage. Une consommation de refroidissement peut apparaître
sans climatisation saisie : c'est le **forfait** ajouté par la méthode selon la zone climatique.

![Figure 17 — déperditions statiques par poste (source : Izuba énergies, « Découvrir Pléiades »)](img/f_deperditions.png){width=11cm}

![Figure 18 — décomposition du Cep par usage, comparée au Cep max (source : Izuba énergies, « Découvrir Pléiades »)](img/f_cep.png){width=11cm}

**ACV** : calcul RE2020 ACV lancé séparément, après vérification des **Associations ACV** ![](img/ic_acv.png){height=0.5cm} (fiches
associées aux composants), des données RSEE (projet, parcelle, bâtiment, zone : chantier, eau) et ajout des
éléments hors thermique (lot 13 photovoltaïque, émetteurs, chaudière, ventilation, **macro-composants**
comme « Compléments pour maçonnerie courante »). Les données par défaut sont pénalisantes : les remplacer
par des FDES dès que possible.

# Annexe A — Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Fond de plan sur un serveur ou un cloud | Saisie figée | Copier en local |
| DWG récent ou polylignes | Rien n'apparaît, accroche absente | DWG 2007, Décomposer |
| Dessin commencé avant le calage du fond | Échelle fausse | Caler puis dessiner |
| Nord non réglé | Orientations fausses | Section Environnement › Orientation |
| Points rouges restants | « Plan non analysé » | Effacer les points et bouts de segments |
| Mur entre garage et logement dans le mauvais sens | Isolant côté non chauffé | Définir le sens de la composition |
| Local ouvert modélisé avec une paroi ouverte | Pièce comptée chauffée | Ne pas modéliser la pièce |
| Couverture laissée en contact « comble » | Déperditions fausses | Contact extérieur |
| Fenêtre de toit posée avec Portes et fenêtres | Baie mal placée | Feuille Toitures |
| Menuiserie coupée par un point | Menuiserie en rouge | Supprimer le point ou couper la baie |
| Sw ou TL aberrants | Bbio et DH faux | Valeurs fabricant ou calculées |
| Isolant non certifié sans majoration | U sous-estimé | λ + 15 % |
| Ponts « avis technique » sans référence | Non justifiable | Référence de l'avis au dossier |
| Altitude saisie par tranche | Mauvais climat | Altitude réelle du terrain |
| Bouche de ventilation en double | Échec du calcul | Une seule bouche par assemblage |
| Débits baissés pour gagner sur le Cep | Non réglementaire | Débits hygiéniques minimum |

# Annexe B — Projet d'exemple « Découvrir Pléiades »

Le module 2 de la mallette Izuba (maison T2 de plain-pied, combles perdus, garage accolé) donne un jeu de données
complet pour s'entraîner. Durée indicative de la saisie : **4 h** (vidéo 0,5 h, bibliothèque et défauts 1 h,
saisie en plan 2 h, ponts thermiques 0,5 h).

![Figure 19 — maquette 3D du projet d'exemple après saisie (source : Izuba énergies, « Découvrir Pléiades »)](img/f_3d.png){width=11cm}

| Composition (ext. → int.) | Couches | U (W/m²K) |
|---|---|---|
| Mur extérieur isolé | parpaing 20 + laine de verre 8 cm (λ 0,041) + lame d'air 1,5 cm + BA13 | 0,43 |
| Plafond sous combles perdus | laine de verre 20 cm (λ 0,041) + plâtre 1 cm | 0,20 |
| Plancher bas | chape 5 cm + hourdis béton 16 + PSE 10 cm (λ 0,039) | 0,37 |
| Mur extérieur du garage | parpaing 20 | 5,26 |
| Mur sur garage | comme le mur extérieur isolé | 0,43 |
| Refend lourd | parpaing 20 | 5,26 |
| Cloison légère | BA13 + lame d'air 1,5 cm + BA13 | 4,17 |

| Pont thermique (catalogue simplifié Th-Bât) | Code | ψ (W/m·K) |
|---|---|---|
| ITI – plancher bas sur VS / mur extérieur, maçonnerie courante | 1.2 | 0,60 |
| ITI – angle sortant, maçonnerie courante | 4.1 | 0,02 |
| ITI – mur / refend, maçonnerie courante | 4.3 | 0,34 |
| Mur / refend sur décroché | 4.4 | 0,36 |
| ITI – plancher haut / mur extérieur, maçonnerie courante | 3.1 | 0,07 |
| ITI – tableau ou linteau, maçonnerie courante | – | 0,00 |
| ITI – appui de fenêtre, maçonnerie courante | 5.1 | 0,06 |

Menuiseries : bois double vitrage peu émissif argon, posées à 0,20 m du nu extérieur. Pour la partie RE2020
(module 7) : Fabrègues (34), zone H3, 50 m d'altitude ; chaudière gaz à condensation mixte importée d'EDIBATEC,
radiateurs à eau chaude thermostatiques, VMC hygro importée avec le module ALDES. Le résultat de base n'est pas
conforme (Bbio et DH) : la mallette propose ensuite d'améliorer l'enveloppe (inertie, protections solaires,
isolation) avant les systèmes, puis les énergies renouvelables (démarche négaWatt).

Ces valeurs sont celles d'un exercice pédagogique, pas des valeurs à reprendre sur un projet.

# Annexe C — Sources

**Documentation officielle Izuba (docs.izuba.fr) :**

- Informations générales (Modeleur) ; Description de l'interface (Modeleur)
- Onglet Plan (Modeleur) ; Naviguer et dessiner ; FAQ Modeleur 04 (fond de plan) ; FAQ Alcyone 2 (import DWG)
- Compositions par défaut (Modeleur) ; Définir les caractéristiques d'une paroi
- Portes et fenêtres (Onglet Plan et Feuille Plan du Modeleur) ; Caractéristiques des pièces
- Feuille RE2020 - RT2012 - RT Ex ; Surfaces à exclure
- Organisation générale de la RE2020 Énergie / RT2012 ; Projet ; Groupe
- Lancer les calculs RE2020 Énergie

**Mallette « Découvrir Pléiades » (Izuba énergies, licence CC BY-NC-SA)**, lue en entier :
présentation, modules 1 (Introduction), 2 (Saisie Modeleur), 3 (Dimensionnement chauffage), 4 (STD), 5 (SED),
6 (RT 2012), 7 (RE 2020 Énergie et ACV), 8 (DPE), 9 (RT existant), 10 (Climatisation) et 11 (QAI INDALO).
Captures d'écran, icônes et projet d'exemple reproduits avec mention de la source.

**Vidéos Izuba énergies (YouTube) :**

- « Découvrir Pléiades — Module 2 — Saisie MODELEUR », parties 1 et 2 (mallette pédagogique)
- « Tutoriel : Découvrir le dessin avec Pléiades MODELEUR » (11 min)
- « Tutoriel : Découvrir la RE 2020 énergie dans Pléiades »
- « Rendez-Vous Pléiades n°1 : Saisie Modeleur »
- Playlists « Mallette pédagogique Découvrir Pléiades » et « Tutos logiciels »

**Textes :** arrêté du 4 août 2021 (exigences RE2020), méthode Th-BCE 2020, règles Th-Bât (Th-U, fascicule ponts
thermiques).

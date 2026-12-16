---
title: "Réaliser une étude RE2020 dans Pléiades"
subtitle: "Pas à pas, de la création du projet au lancement du calcul — Pléiades 6.26 — maison individuelle"
author: "DEEP-WATT — document interne"
date: "Décembre 2026"
lang: fr
---

# Objet et mode d'emploi

Ce guide permet de saisir **seul et sans rien oublier** une étude **RE2020 (énergie et ACV)** d'une maison
individuelle dans **Pléiades 6.26** (Izuba énergies), jusqu'au lancement du calcul. Les captures ont été faites
sur la version **6.26.7.4** avec un projet réel du bureau (données client masquées).

**Comment l'utiliser :**

- Suivre les étapes **dans l'ordre**. Elles suivent les onglets du ruban **de gauche à droite** :
  Fichier › Modules › Défaut › Bibliothèque › Plan › RE2020 Énergie › RE2020 ACV › 3D › Calcul.
- Garder à côté la **checklist** imprimée (document séparé) et cocher au fur et à mesure.
- Les encadrés **« Piège »** signalent les valeurs par défaut de Pléiades qui font échouer un calcul ou
  donnent un résultat faux sans message d'erreur.

![Figure 1 — déroulé d'une étude dans Pléiades 6](img/v6_deroule.png){width=16.5cm}

| Étape | Onglet | Ce que l'on fait | Temps indicatif |
|---|---|---|---|
| 0 | — | Réunir le dossier | 15 min |
| 1–2 | Fichier, Modules | Créer le projet, n'afficher que la RE2020 | 5 min |
| 3 | Défaut | Compositions, contacts, menuiseries et ponts par défaut | 10 min |
| 4 | Bibliothèque | Créer parois, menuiseries, protections, ponts, équipements | 45 min |
| 5 | Plan | Niveaux, fond de plan DWG, nord, échelle, dessin | 45 min |
| 6 | Plan | Pièces (parties de bâtiment, usages), parois ouvertes | 15 min |
| 7 | Plan | Compositions, contacts, menuiseries, masques | 30 min |
| 8 | Plan (feuilles) | Toitures, Hauteur dalles, Ponts thermiques | 20 min |
| 9 | Plan (feuille RE2020) | Zonage, surfaces exclues | 10 min |
| 10 | RE2020 Énergie | Projet, Bâtiment (RSEE, articles), Zone, Groupe, espace tampon | 20 min |
| 11 | RE2020 Énergie | Systèmes : génération, ventilation, émetteurs, ECS, PV | 20 min |
| 12 | RE2020 ACV | Associations ACV, compléments | 20 min |
| 13–14 | 3D, Calcul | Contrôles, lancement Th-DBC | 10 min |

# Étape 0 — Réunir le dossier avant d'ouvrir Pléiades

| Document | Ce qu'on y lit |
|---|---|
| Plans de chaque niveau (**DWG** de préférence) | contours, cloisons, menuiseries, noms et surfaces des pièces |
| Coupe(s) | hauteurs sous plafond, épaisseurs de dalles, acrotères, combles |
| Façades | hauteurs et allèges des baies, débords, volets, brise-soleil |
| Plan de masse | **nord**, bâtiments voisins, arbres, mitoyenneté |
| Notice / CCTP | compositions (isolants, λ, **certification ACERMI**), menuiseries (Uw, Sw, TL), systèmes |
| Fiches techniques | PAC (EDIBATEC / avis technique), VMC (avis technique), ballon, PV |
| Données administratives | adresse, code postal, **date de dépôt du PC**, cadastre, maître d'ouvrage |

**Règles fichiers :**

- Copier plans et projet **en local** sur le poste : un fond de plan sur un serveur, OneDrive ou Google Drive
  peut figer la saisie.
- Un isolant **sans certification** (pas d'ACERMI) : prévoir la majoration de **λ de +15 %**.

# Étape 1 — Créer le projet (Accueil et Fichier)

1. Lancer **Pléiades**. Dans l'**Accueil**, colonne de gauche, cliquer **Modeleur**, puis **Nouveau projet**.
   L'Accueil donne aussi accès à la **Bibliothèque** générale, aux **Résultats**, à l'Éditeur et à ACV Equer ;
   la liste de droite rappelle l'historique des projets et de leurs variantes.

![Figure 2 — Accueil : Bibliothèque, Modeleur, Résultats ; Nouveau projet, Ouvrir un fichier](img/v6_accueil.png){width=15cm}

2. **Fichier › Enregistrer sous** tout de suite (fichier **.plxm**), nom du type
   `AAAA-MM_Client_Commune.plxm`. Enregistrer ensuite régulièrement (**Ctrl + S**).
3. Le menu **Fichier** contient aussi : **Ouvrir** (projets récents et **Sauvegardes automatiques**, utiles après
   un plantage), Importer BIM / Export BIM, Synchronisation, **Configuration**.

![Figure 3 — menu Fichier › Ouvrir : projets récents et sauvegardes automatiques](img/v6_fichier.png){width=13cm}

# Étape 2 — Onglet Modules

1. Onglet **Modules** : saisir le **Nom du projet** et le **Nom de la variante** (par exemple « Base PC » ;
   les variantes suivantes servent à comparer des solutions), et un commentaire.
2. Dans la grille, colonne **Neuf RE2020**, cocher **RE2020 Énergie** et **RE2020 ACV**.
3. **Décocher tout le reste** (RT2012, RT existant, DPE, STD, AMAPOLA, dimensionnements…) : le ruban et les
   feuilles du plan deviennent plus simples et on ne mélange pas les saisies. On peut les réafficher plus tard.

![Figure 4 — onglet Modules : nom du projet, variante et modules affichés](img/v6_modules.png){width=16cm}

# Étape 3 — Onglet Défaut (valeurs par défaut)

Le Modeleur reconnaît le type de chaque paroi dessinée (mur extérieur, plancher bas…) et lui applique la valeur
par défaut de cet onglet. **Mettre ici les éléments les plus fréquents du projet** : il restera peu de parois à
corriger à la main. Les compositions doivent d'abord exister dans la bibliothèque (étape 4) : en pratique on fait
l'étape 4, puis on revient ici.

![Figure 5 — onglet Défaut : compositions, contacts, états de surface, menuiseries et ponts thermiques par défaut](img/v6_defaut.png){width=16cm}

1. **Composition par défaut des parois** (crayon à droite de chaque ligne) :
   Paroi externe, Paroi interne (en général la cloison légère), Plancher intermédiaire, Plancher bas,
   Pl. bas sur extérieur (porte-à-faux), Toiture / Pl. haut.
2. **Contacts par défaut** :
   - plancher bas : **Vide sanitaire / sous-sol** ou **Sol** (terre-plein). Avec « Sol », laisser la
     **conductivité du sol λ = 2** sauf étude de sol ;
   - plancher haut : **Comble ventilé** ou **Extérieur** (toiture-terrasse, rampants).
3. **États de surface** : les valeurs par défaut (α = 0,6) conviennent sauf façade très claire ou très foncée.
4. **Menuiseries par défaut** : la fenêtre et la porte les plus courantes, avec leurs **ponts thermiques
   d'appui, de seuil, de linteau et de tableau**, et leurs dimensions : fenêtre 1,00 × 1,15 m, **allège 0,90 m**,
   **retrait 0,20 m** (ou case **Nu intérieur**), porte 2,04 × 0,83 m. Mettre les valeurs du projet.
5. **Ponts thermiques par défaut** : Plancher haut, Plancher inter., Plancher bas, Mur de refend, Angle sortant
   (< 135°), Angle rentrant (> 225°). Choisir les ψ cohérents avec le mode d'isolation (ITE / ITI) et les rupteurs.
6. Bouton **Contacts Th-Bat** (ruban) : coefficients des locaux non chauffés si besoin.
7. Les **Jeux de caractéristiques prédéfinis** (en haut) permettent d'enregistrer ces réglages pour les
   réutiliser sur un autre projet du même constructeur.

# Étape 4 — Onglet Bibliothèque (préparer les éléments du projet)

La **bibliothèque générale** est commune à tous les projets ; la **bibliothèque projet** ne contient que les
éléments du projet en cours. Importer un élément de la générale en fait une **copie** dans le projet : la modifier
ne change que le projet.

![Figure 6 — onglet Bibliothèque : rubriques à gauche, boutons d'import, d'export et de nettoyage](img/v6_biblio.png){width=16cm}

**Rubriques utiles en RE2020 :** Parois (Matériaux, Éléments, **Compositions**, États de surface),
Menuiseries (**Fenêtres/Portes**, **Protections**, Ouvertures), Ponts thermiques (linéiques, menuiseries,
intégrés), Chauffage/ECS/Clim (émetteurs, générateurs à combustion, **générateurs thermodynamiques**, ballons…),
Ventilations (bouches, entrées d'air, **assemblages**, **ventilations mécaniques**), Photovoltaïque.

**Boutons :** sous chaque liste : **Importer depuis biblio**, **Nouveau**, **Nouvelle comp. multiple**,
**Remplacer dans le projet**, **Effacer les éléments inutilisés**, **Import Turtwell**, **Exporter tout en biblio** ;
à gauche : Importer tout depuis la bibliothèque, Supprimer tous les éléments inutilisés, Comparer…

## 4.1 Compositions de parois

![Figure 7 — compositions du projet : une par type de paroi réellement présent](img/v6_compositions.png){width=15cm}

Créer au minimum : **mur extérieur**, **mur sur local non chauffé** (garage), **cloison légère**,
**refend lourd** s'il y en a, **plancher bas**, **plancher intermédiaire**, **toiture-terrasse** ou
**plafond sous combles**, **rampants** si combles aménagés.

1. **Importer depuis biblio** une composition proche (ou **Nouveau**), puis **Editer**.
2. Onglet **Caractéristiques thermiques** :
   - **Mur lourd** ou **Cloison légère** : ce choix conditionne les ponts thermiques de refend ;
   - **Afficher les matériaux/éléments/MCP/Ponts**, puis glisser les couches **de l'extérieur vers l'intérieur**
     (la flèche Extérieur → Intérieur est rappelée à droite) ;
   - un **élément** a une résistance fixe (brique, BA13) ; un **matériau** a une épaisseur modifiable (isolant) :
     saisir l'épaisseur en **cm** ;
   - contrôler le **R total** (et l'U qui en découle) avec la notice ou l'avis technique.

![Figure 8 — composition « Mur extérieur » : brique R 1,45 + 2 isolants + BA13, R total 9,14 m²·K/W](img/v6_compo_thermique.png){width=14cm}

3. Onglet **Données RT/RE** (données reprises dans le RSET) :
   - **Type paroi** (paroi verticale…), **Nature paroi** (mur extérieur…), **Système de construction**
     (**ITI**, ITE, ITR…) ;
   - **Épaisseur** et **Résistance isolant** : laisser **Automatique d'après matériaux** cochée ;
   - **Origine des données de l'isolant** : « Marquage CE système 1+ » / ACERMI si certifié ; sinon choisir
     l'origine non certifiée **et** majorer le λ de **+15 %** ;
   - ne cocher **Forcer Up** / **Forcer Sf** que sur justificatif.

![Figure 9 — onglet Données RT/RE : type, nature, système de construction (ITI), isolant 26 cm, R 7,65](img/v6_compo_rtre.png){width=14cm}

4. Onglet **ACV** : base **INIES**. Cliquer **Définir à partir des matériaux/éléments/MCP** : chaque couche
   reçoit une fiche (FDES ou donnée par défaut) et un **lot** (3.3 façades, 5.2 doublages…).
   Vérifier chaque **Correspondance** ; ajouter en **Éléments ACV supplémentaires** ce qui n'est pas dans
   la composition thermique (rails, colle, deuxième épaisseur d'isolant…), avec son coefficient.

![Figure 10 — onglet ACV : fiches INIES et lots associés à chaque couche, éléments supplémentaires](img/v6_compo_acv.png){width=14cm}

> **Piège :** une composition dont l'onglet **ACV** est vide fait manquer des postes dans l'Ic construction ;
> une isolation **non certifiée** non majorée sous-estime l'U.

## 4.2 Fenêtres, portes et protections

Rubrique **Fenêtres/Portes** : importer une menuiserie proche puis l'éditer. Une fiche par **type réel**
(fenêtre, porte-fenêtre, coulissant, porte d'entrée, porte de garage, porte vers local non chauffé).

1. En haut : **Porte** ou **Fenêtre**, nombre de vitrages.
2. Onglet **Global**, **Valeurs connues** (cas courant, valeurs fabricant) :
   - **Hauteur / Largeur** de la menuiserie de référence ;
   - **Sans protection** : **Uw vertical**, Uw horizontal, **Tl global**, **Sw-C** (hiver) et **Sw-E** (été) ;
   - **Avec protection** : choisir la protection (**Sélection**, par exemple volet roulant
     « Protection solaire extérieure opaque et claire »), puis Uw et Sw avec protection fermée ;
   - **Ouverture** : mode d'ouverture (coulissante, battante…), utilisé pour le confort d'été.

![Figure 11 — fiche d'une porte-fenêtre, onglet Global : Uw 1,4, Sw 0,4, Tl 0,6, volet roulant, ouverture coulissante](img/v6_fenetre_global.png){width=16cm}

3. Onglet **Données RT/RE** : **Type** (fenêtre, porte-fenêtre…), **Type menuiserie** (PVC, alu à rupture de
   pont, bois…), **Source de Ug** et **Ug**, **Source de Uw**, composition du vitrage (épaisseurs, traitement
   peu émissif, gaz argon).

![Figure 12 — onglet Données RT/RE de la menuiserie : alu RPT, Ug 1,1, DV 4/16/4 argon](img/v6_fenetre_rtre.png){width=16cm}

4. Onglet **ACV** : vérifier la correspondance (par exemple « Fenêtres coulissantes en profilés aluminium »,
   lot 6.2).

![Figure 13 — onglet ACV de la menuiserie](img/v6_fenetre_acv.png){width=16cm}

5. Bouton **Import EDIBATEC** : remplit la fiche depuis la base fabricants si le produit y est.

> **Piège :** un **Sw** très faible sur un vitrage clair (0,08 par exemple) ou un Tl à 0 fausse le Bbio, le DH
> et l'article 23. Les caractères `/ \ : < > " * ?` sont **refusés** dans les noms et compléments.

## 4.3 Ponts thermiques

- **Ponts thermiques linéiques** : on ne les crée pas, on les **importe depuis la bibliothèque générale**
  (catalogues Th-Bât, rupteurs). Pour un rupteur sous avis technique, créer dans la bibliothèque générale un pont
  personnalisé (type de liaison + ψ de l'avis) et noter la référence de l'avis.
- **Ponts thermiques menuiseries** : appui, linteau, tableau, seuil (ψ selon la pose : nu intérieur, tunnel…).
- **Ponts thermiques intégrés** : rails, ossatures, fixations, déclarés dans la composition.

## 4.4 Équipements

Importer dans la bibliothèque projet les équipements du dossier, ils seront reliés à l'étape 11 :

- **Générateurs thermodynamiques** : la PAC (de préférence via **Import EDIBATEC**) ; **Ballons** si séparé ;
- **Émetteurs chaud/froid** : radiateurs à eau, plancher chauffant… ;
- **Ventilations mécaniques** (le caisson) et **Assemblages** (caisson + bouches + entrées d'air selon l'avis
  technique) ;
- **Photovoltaïque** : modules, onduleur, système.

Avant de passer au plan, revenir à l'**étape 3** pour choisir ces compositions et menuiseries **par défaut**.

# Étape 5 — Onglet Plan : niveaux, fond de plan, nord, dessin

![Figure 14 — onglet Plan : ruban (Niveaux, Fond de plan, Environnement, Dessin, Outils), outils à gauche, affichages à droite, feuilles en bas](img/v6_plan_vide.png){width=16cm}

**Repères :** ruban en haut ; **barre d'outils de gauche** (dessin, pièces, parois, menuiseries, masques) ;
**barre de droite** (affichage des cotes, surfaces, noms, fond de plan) ; **feuilles en bas** :
Environnement urbain, **Plan**, **Toitures**, **Hauteur dalles**, Ventilations, **RE2020/RT2012/RTex**,
**Ponts thermiques**. La barre d'état (en bas) doit afficher **« Plan analysé »**.

## 5.1 Niveaux

1. Ruban › **Gestion niveaux**. Pour chaque niveau : **Nom** (RDC, R+1…), **Hauteur sous dalle** (lue sur la
   coupe), case **Sous-sol** pour un niveau enterré.
2. Contrôler le tableau du bas : **Composition dalle**, **Ep. dalle**, **H. ss dalle**, **Altitude**.
3. Boutons **Copier niveau sélectionné** / **Copier le périmètre sélectionné** : pour créer l'étage à partir du RDC.
4. Changer de niveau : **flèches** à gauche du nom du niveau dans le ruban.

![Figure 15 — gestionnaire de niveaux](img/v6_niveaux.png){width=16cm}

## 5.2 Importer le fond de plan (DWG)

1. Ruban › Fond de plan › **Importer**. Dans la fenêtre Windows, changer le filtre de type de fichier
   (en bas à droite, images par défaut) pour **DWG/DXF** ou **PDF**.
2. Fenêtre **Aperçu DWG/DXF** :
   - **Présentation : Model** (sinon pas d'accroche magnétique) ;
   - **ne cocher que les calques utiles** (murs, menuiseries, cotes, textes des pièces) ;
     décocher mobilier, terrain, hachures, annotations ;
   - régler la **Transparence** (fond pâle pour bien voir son tracé) ;
   - si rien n'apparaît : **« Si vous ne voyez rien, cliquez ici pour essayer de corriger »**.
3. Un **PDF** ou une image s'importe aussi (150 dpi), mais **sans accroche magnétique**.

![Figure 16 — Aperçu DWG/DXF : présentation Model, choix des calques, transparence](img/v6_dwg.png){width=15cm}

**DWG qui ne s'importe pas** : le copier en local ; le réenregistrer en **DWG 2007** (AutoCAD ou DWG TrueView) ;
**Décomposer** les blocs ; en dernier recours, l'exporter en PDF.

4. **Propriétés** et **Ajuster** (ruban, Fond de plan) : recaler le fond d'un étage sur celui du RDC
   (déplacement, échelle).

## 5.3 Nord et échelle

1. **Orientation** (ruban, Environnement) : faire correspondre la flèche **N** au nord du plan de masse.
   Une erreur de nord fausse toutes les orientations de baies (Bbio, DH).
2. **Échelle** : tracer une ligne sur une **cote connue** (une façade cotée) et lire la longueur affichée.
   Si elle diffère, corriger avant de dessiner (Propriétés / Ajuster du fond de plan). Effacer la ligne d'essai.

## 5.4 Dessiner

| Action | Comment |
|---|---|
| Ligne, ligne continue, rectangle | outils de la barre de gauche ; clic droit pour lever le crayon |
| Longueur imposée | taper la longueur au clavier puis Entrée pendant le tracé |
| Tracé horizontal / vertical | **Maj** maintenu, ou **Mode tracé** (ruban) |
| Accroche magnétique DWG | bouton **CAD magnétique** (ruban) ; **Alt** maintenu = désactivée |
| Milieu d'un segment DWG | **Ctrl** maintenu |
| Copier un niveau sur l'autre | **Ctrl + C**, changer de niveau, **Ctrl + V** |
| Annuler / rétablir | ruban Edition |
| Effacer | bouton **Effacer** (gomme) ou sélection + **Suppr** |

1. **Murs extérieurs** : tracer le contour (par défaut au **nu intérieur** ; réglage avec l'outil
   **Axe des murs**, étape 6).
2. **Cloisons** : tracer **à l'axe**.
3. **Fermer chaque pièce**. Supprimer les points et segments **rouges** et les points inutiles.
4. Barre d'état : **« Plan analysé »**. « Plan non analysé » = contour ouvert, segments croisés ou point isolé.
5. Pour l'étage : **Copier le périmètre** (gestionnaire de niveaux), puis adapter.

![Figure 17 — plan analysé, fond DWG transparent, nord réglé](img/v6_plan.png){width=16cm}

# Étape 6 — Plan : pièces, logement, parois ouvertes

## 6.1 Parties de bâtiment (le logement)

Outil **cube rouge** (barre de gauche) › fenêtre **Définir les parties de bâtiment** :

1. **Partie** : « Partie par défaut 0 » (créer avec **+** si besoin) ; **Bâtiment** : Bâtiment 1 ;
   **Type : Appartement** (= logement, y compris maison individuelle).
2. Cliquer sur toutes les **pièces du logement** (ou tracer un rectangle autour). Le **nombre de pièces
   principales** s'affiche (6 ici).
3. Laisser le **garage** et les locaux non chauffés **hors** partie de bâtiment (« partie non définie »).

![Figure 18 — parties de bâtiment : pièces du logement en jaune, garage hors logement](img/v6_parties.png){width=16cm}

## 6.2 Usages et noms des pièces

Outil **cube jaune** › menu : **Définir les usages des pièces**, Définir la hauteur de faux-plafond,
**Nom des pièces**, définir une pièce comme **masque proche** ou comme **l'extérieur**, revenir à « normale »,
ensemble de pièces pour les filtres.

![Figure 19 — menu de l'outil Pièces (cube jaune)](img/v6_menu_pieces.png){width=16cm}

1. **Définir les usages des pièces**, type **Appartement**, cocher **Définir automatiquement le nom des pièces
   depuis l'usage** et **Un seul usage par pièce**.
2. Cocher un usage (Séjour, Cuisine, Chambre principale, Autre chambre, Salle de bain principale, WC,
   Circulation-entrée, Cellier, Escalier, **Vide**, Dressing…) puis cliquer sur les pièces concernées.
   Clic droit sur une pièce = récupérer son usage.
3. Ces usages servent à **proposer les débits de ventilation** et à déterminer la typologie (T4, T5…).

![Figure 20 — usages des pièces du logement](img/v6_usages.png){width=16cm}

## 6.3 Parois ouvertes (cuisine ouverte, trémie, double hauteur)

Outil **Changer le statut des murs / planchers** (barre de gauche) :

- **Paroi / plancher solide** : cas normal ;
- **Séparateur de plancher / plancher ouvert** : une seule pièce (cuisine ouverte sur séjour) ;
- **Séparateur de pièce / plancher ouvert** : deux pièces nommées, sans paroi thermique (trémie d'escalier,
  vide sur séjour).

Choisir le statut puis cliquer sur la paroi (ou tracer un rectangle ; cases « parois » / « planchers »).

![Figure 21 — statut des murs et planchers](img/v6_statut.png){width=16cm}

> **Piège :** une paroi ouverte entre deux pièces de zones différentes (logement / garage) supprime l'échange
> thermique. Un local ouvert sur l'extérieur (préau, abri) ne se dessine pas comme une pièce.

# Étape 7 — Plan : compositions, contacts, menuiseries, masques

## 7.1 Compositions des parois

Outil **Changement de composition** (icône à rayures) : la liste affiche chaque composition avec sa **couleur**.

1. Choisir la composition, puis **cliquer sur les parois** (ou tracer un rectangle ; cocher « parois » et/ou
   « planchers »). Clic droit sur une paroi = récupérer sa composition.
2. Vérifier toutes les couleurs : mur extérieur, **mur sur garage**, cloisons, plancher bas, plancher
   intermédiaire, toiture.
3. **Sens de la composition** (outil voisin, flèches) : sur un mur dissymétrique entre logement et garage,
   l'ordre des couches doit correspondre à la réalité (isolant du côté où il est réellement posé) ; un clic
   inverse le sens.

![Figure 22 — palette Changement de composition : chaque composition a sa couleur sur le plan](img/v6_compo_palette.png){width=16cm}

## 7.2 Axe des murs

Outil **Axe des murs** : position du trait par rapport à l'épaisseur du mur (Défaut, Intérieur, Extérieur,
Personnalisé) et **accroche** des murs extérieurs (**Intérieur** par défaut). Les surfaces des pièces en
dépendent : vérifier qu'elles correspondent aux surfaces des plans.

![Figure 23 — axe des murs et accroche par composition](img/v6_axe.png){width=16cm}

## 7.3 Contacts

Outil **Changement de contact** (maison rouge) : **Extérieur**, **Sol** (terre-plein), **Vide sanitaire /
Sous-sol**, **Combles**, **Mitoyen**, ou « Contact par défaut ». Cliquer sur la paroi ou la pièce (rectangle
possible, cases parois / planchers). Exemples : garage sur terre-plein alors que la maison est sur vide
sanitaire ; mur mitoyen ; paroi enterrée. Bouton **Définir les contacts Th-Bat** pour les cas particuliers.

![Figure 24 — changement de contact](img/v6_contacts.png){width=16cm}

## 7.4 Portes et fenêtres

Outil **Portes et fenêtres** :

1. **Type** : **Fenêtre par défaut**, **Porte par défaut**, ou **Sélection** dans la bibliothèque projet.
2. Onglet **Dimensions et ponts thermiques** :
   - **Retrait** (distance au nu extérieur) ou **Nu intérieur** ; **Allège** (0 pour une porte-fenêtre) ;
   - **Taille exacte** en **cotes tableau** (Hauteur, Largeur), ou en % ; « Entièrement vitré » pour un pignon ;
   - **Pont appui**, **Pont linteau**, **Pont tableau** (Défaut ou choisi), avec leur ψ.
3. **Exposition au bruit** : Automatique ; **local de sommeil** et **occupation passagère** : « Définie par pièce ».
4. Survoler la paroi, puis **clic gauche** pour poser. Clic gauche sur une baie = la modifier ;
   cliquer-glisser = la déplacer ; **clic droit** = la supprimer.
5. Le tableau **Liste des ouvertures groupées par caractéristiques** permet de **contrôler et modifier par lot**
   (type, hauteur, largeur, retrait, allège) : le relire en entier avec les plans de façade.

![Figure 25 — palette Portes et fenêtres : dimensions, ponts thermiques, liste des ouvertures par type](img/v6_menuiseries.png){width=16cm}

> **Piège :** dimensions toujours **en tableau**. Une baie coupée par un point de construction apparaît en rouge :
> supprimer le point ou déplacer la baie. Contrôle rapide : surface de baies **≥ 1/6 de la SHAB** (article 23.2).

## 7.5 Masques intégrés

- **Masques intégrés des parois** : débord haut (avancée de toiture), joues gauche / droite, **balcon** ;
  profondeur et position. S'applique à toutes les baies de la paroi.
- **Masques intégrés des ouvertures** : idem pour une baie précise (brise-soleil fixe), avec transparence.

![Figure 26 — masques intégrés des parois](img/v6_masques_parois.png){width=16cm}

![Figure 27 — masques intégrés des ouvertures](img/v6_masques_baies.png){width=16cm}

## 7.6 Surfaces à exclure de la SHAB

Outil **Définir les surfaces à exclure** (case jaune barrée) : cocher **Exclure la surface de la SHAB/SURT** puis
cliquer sur les pièces concernées : **trémies d'escalier**, gaines, parties de **hauteur < 1,80 m**, vides.
Les espaces tampons (garage) sont exclus automatiquement : ne pas les exclure une seconde fois.

![Figure 28 — surfaces à exclure de la SHAB](img/v6_exclure.png){width=16cm}

# Étape 8 — Feuilles Toitures, Hauteur dalles, Ventilations, Ponts thermiques

## 8.1 Feuille Toitures

Le périmètre du niveau s'affiche en magenta. **Toiture-terrasse ou combles perdus** avec la bonne composition
et le bon contact par défaut : rien à dessiner. **Toiture inclinée, rampants, combles aménagés** :

1. se placer au niveau sous toiture ; tracer **faîtages et arêtes** ;
2. pour chaque pan : « toiture inclinée extérieure », hauteurs de **trois points** non alignés ;
3. affecter la composition (rampant, couverture) et le contact **extérieur** ;
4. **fenêtres de toit** : à saisir dans cette feuille, **pas** avec l'outil Portes et fenêtres.

![Figure 29 — feuille Toitures](img/v6_toitures.png){width=16cm}

## 8.2 Feuille Hauteur dalles

Vérifier par pièce les hauteurs et épaisseurs de dalles (demi-niveaux, décaissés, plafonds rampants). Elles
doivent correspondre à la coupe et au gestionnaire de niveaux.

## 8.3 Feuille Ventilations

Permet de placer graphiquement bouches et entrées d'air. En RE2020, la ventilation est décrite par
l'**assemblage** dans l'onglet RE2020 Énergie (étape 11) : cette feuille est facultative.

![Figure 30 — feuille Ventilations](img/v6_ventilations.png){width=16cm}

## 8.4 Feuille Ponts thermiques

![Figure 31 — feuille Ponts thermiques : outils d'affichage et de modification des liaisons (gauche)](img/v6_feuille_ponts.png){width=16cm}

1. Faire d'abord le **zonage** (étape 9) : Pléiades place mieux les ponts quand il connaît le garage.
2. **Afficher** les ponts par type (outils de gauche) : **verticaux** (angles, refends), puis **horizontaux**
   (plancher bas, intermédiaire, haut). Ponts par défaut en gris, ponts **forcés** en vert.
3. Pour corriger : choisir le pont dans la bibliothèque, cliquer sur la liaison, **indiquer la pièce chauffée**.
4. **Effacer** les ponts sans objet : entre deux locaux non chauffés, sur cloison légère.
5. Contrôler les exigences : **ratio ψ moyen ≤ 0,33 W/(m²SHAB·K)** et **ψ plancher intermédiaire / mur ≤ 0,60
   W/(m·K)**. Garder la référence des avis techniques (rupteurs).

# Étape 9 — Feuille RE2020/RT2012/RTex (zonage)

![Figure 32 — feuille RE2020 : logement (vert) et garage en espace tampon (violet)](img/v6_feuille_re2020.png){width=16cm}

Outils de la barre de gauche (de haut en bas) : **zonage** (affecter les pièces), **locaux de sommeil**,
**occupation passagère**, pièces, surfaces à exclure, **éclairage**, autonomie en lumière naturelle.

1. **Zonage** : choisir dans la liste le **Groupe** (logement) puis cliquer sur toutes les pièces chauffées ;
   choisir l'**Espace tampon** (créé à l'étape 10.5) puis cliquer sur le garage.
2. **Locaux de sommeil** : chambres. **Occupation passagère** : WC, salle de bains, entrée.
3. **Éclairage** : laisser le défaut en logement.
4. Vérifier dans l'arborescence RE2020 qu'il ne reste **rien sous « Pièces non zonées »** et qu'aucun libellé
   rouge **« Bâtiment / Zone / Groupe sans pièces »** n'apparaît.

# Étape 10 — Onglet RE2020 Énergie : Projet, Bâtiment, Zone, Groupe

L'arborescence (à gauche) a quatre niveaux : **Projet › Bâtiment (B) › Zone (Z) › Groupe (G)** et les pièces.
Les **systèmes** se rattachent à différents niveaux (étape 11). Les filtres B, Z, G et le bouton **Tout** en haut
de l'arborescence limitent l'affichage. « **Voir les éléments à ajouter** » (en bas) liste ce qui peut être créé.

![Figure 33 — arborescence complète d'une maison : génération (Projet), caisson (Zone), émetteurs et assemblage (Groupe), pièces, espace tampon Garage](img/v6_arbre.png){width=16cm}

## 10.1 Projet

1. **Département** (la zone climatique s'affiche : 42 Loire = H1c), **Littoral** si à moins de 10 km de la mer,
   **Altitude réelle** du terrain (calculette à droite).
2. **Données administratives** › **Opération** : nom, adresse via **Chercher l'adresse dans la base nationale**
   puis **Remplir avec la proposition** (remplit code postal, ville, **code INSEE**, id BAN) ;
   **Référence cadastrale** (ou Parcelle non-cadastrée, ou **Sélection sur la carte**).
3. Onglets **Maître d'ouvrage**, **Maître d'œuvre**, **BET thermique** (DEEP-WATT), BET environnement,
   Bureau de contrôle, Certificateur, Entreprises : remplir ce qui est connu.
4. **Données RSEnv** : **Avancement** (APS, PC…), **Type de sol**, **Zone sismique**, Pollution des sols.

![Figure 34 — niveau Projet : département, altitude, données administratives](img/v6_projet.png){width=16cm}

![Figure 35 — Données RSEnv](img/v6_rsenv.png){width=11cm}

## 10.2 Bâtiment

1. **Exposition au bruit par défaut** (BR1 en général), **Usage principal** (maison individuelle et accolée),
   **Type de travaux : Construction neuve**, **Nb de niveaux**.
2. **Fiche RSEE** › **Données générales** : **Emprise au sol (m²)**, **Durée de la construction (mois)**,
   longitude / latitude (case Auto ou **Sélection sur la carte**), nombre de niveaux.

![Figure 36 — Bâtiment › Fiche RSEE › Données générales](img/v6_batiment.png){width=11cm}

> **Piège :** emprise au sol et durée de construction restent à **0** si on ne les saisit pas.

3. **Structure** : type de structure porteuse (maçonnerie, bois…), matériau principal de la structure et de
   remplissage de façade, **type de fondation**, **type principal de plancher**, **type principal de toiture**.

![Figure 37 — Fiche RSEE › Structure](img/v6_structure.png){width=11cm}

4. **Finitions** : cliquer **Proposition automatique**, puis **corriger chaque liste** :
   mur (mode d'isolation **ITE / ITI**, **nature de l'isolant réellement posé**, finition extérieure),
   toiture (mode d'isolation, isolant, couverture, végétalisée), plancher (mode d'isolation, isolant, nature de
   l'espace : terre-plein, vide sanitaire), ouvertures (type de menuiserie, **protection solaire**),
   production électrique (stockage), **gestion active** (GTB), **éclairage** (LED).

![Figure 38 — Finitions : murs](img/v6_finitions1.png){width=11cm}

![Figure 39 — Finitions : ouvertures, production électrique, GTB, éclairage](img/v6_finitions2.png){width=11cm}

> **Piège :** par défaut, toutes les listes de Finitions sont sur **« Autre »**. Elles doivent décrire le projet
> et rester **cohérentes avec les compositions** (isolant du mur = celui de la composition).

5. **Parking** : sans objet en maison individuelle sauf parking couvert.
6. **Articles** (articles de l'arrêté à valider manuellement) : par défaut ils sont sur **Non conforme**.
   Lire chaque article et cocher **Conforme** s'il est respecté (bouton **Cocher tout** puis relecture).
   Les articles marqués **Automatique** (21, 23.2 baies ≥ 1/6, 24, 25) sont vérifiés par le calcul.
   Un article grisé est sans objet.

![Figure 40 — Bâtiment › Articles : articles validés « Conforme », articles automatiques](img/v6_articles.png){width=11cm}

7. **Autres Titres V** : seulement si un Titre V (système non prévu par la méthode) est utilisé.

## 10.3 Zone

1. **Nombre de logements** : 1. **Dérogation sur Ic énergie** (280 kgCO₂/m²) : décochée sauf cas prévu.
2. **Usage** : 1 Bâtiment à usage d'habitation — maison individuelle et accolée.
3. **Nombre d'occupants** (calculette à droite) ; **Surface de façade disponible** si demandée.
4. **Mode de production de chauffage (pour la fiche RSET)** : **Chauffage individuel**.
5. **Géométrie** : **Automatique** (calculée depuis la maquette).

![Figure 41 — Zone : usage, occupants, mode de production de chauffage « individuel »](img/v6_zone.png){width=11cm}

> **Piège :** le mode de production de chauffage est sur **« Collectif par bâtiment »** par défaut : faux pour
> une maison individuelle.

## 10.4 Groupe

1. **Hall** : non (logement).
2. **Débit d'air en occupation (Bbio)** : bouton **Calculette des débits** (débits hygiéniques d'après les usages
   des pièces). Ne pas les sous-estimer.
3. **Indice de perméabilité à l'air Q4Pa-surf** : valeur visée (**0,60 m³/(h·m²) maximum** en maison
   individuelle, **Valeurs proposées**) ; elle sera à justifier par la **mesure en fin de chantier**.
4. **Exposition au bruit** : calculée depuis les baies.
5. **Chauffage/Climatisation** : case **Climatisation** seulement si climatisé ; **Programmation de la relance de
   chauffage** (horloge à heure fixe par défaut).
6. **Inertie automatique (NF EN ISO 13786)** cochée.
7. **Géométrie : Automatique** : SHAB, volume, Δ hauteur baie, comble < 1,80 m sont calculés. Les vérifier
   (SHAB comparée au plan) sans les écraser.

![Figure 42 — Groupe : débit d'air, Q4Pa-surf, relance, inertie](img/v6_groupe.png){width=11cm}

![Figure 43 — Groupe : inertie automatique et géométrie automatique](img/v6_groupe2.png){width=11cm}

## 10.5 Espace tampon (garage, cellier non chauffé)

Créer l'espace tampon (clic droit sur Bâtiment, ou « Voir les éléments à ajouter »), puis :
**Type de local** (Garage…) ; le coefficient **b** est calculé (ne cocher **Forcer la valeur** que sur
justificatif). Y affecter le garage (étape 9).

![Figure 44 — Espace tampon de type Garage](img/v6_tampon.png){width=11cm}

# Étape 11 — Onglet RE2020 Énergie : systèmes

| Niveau de l'arborescence | Ce qu'on y crée |
|---|---|
| Projet | **Génération** (PAC, chaudière, ballon ECS, appoint), **Système photovoltaïque** |
| Zone | **Caisson de ventilation** (VMC) |
| Groupe | **Émetteur** de chauffage, **Émetteur ECS**, **Assemblage de ventilations** |

## 11.1 Génération (PAC, ECS)

1. **Nom**, **Espace tampon** où se trouve la génération (Extérieur / volume chauffé / garage).
2. **Avec accumulation(s)** : cocher **Ballon ECS** (et Ballon chauffage s'il existe).
3. **Ajouter un générateur** : la PAC (ici Alfea Excellia S Duo 9), son **appoint effet Joule**, la
   **production stockage ECS**. Vérifier dans le tableau qui fait le chauffage et qui fait l'ECS.
4. **Gestion des priorités** (cascade), connexion des générateurs à la distribution.
5. Onglets du bas : **Température d'eau**, **Réseaux chaud/froid**, **Réseau ECS**.

![Figure 45 — Génération : PAC double service, appoint Joule, stockage ECS](img/v6_generation.png){width=11cm}

## 11.2 Caisson de ventilation (niveau Zone)

**Type de ventilation** : le caisson de la bibliothèque (VMC hygro B, double flux…) ; **Emplacement** (hors
espace tampon / dans le garage) ; **Nombre**.

![Figure 46 — caisson de ventilation](img/v6_caisson.png){width=11cm}

## 11.3 Émetteur de chauffage (niveau Groupe)

1. **Type d'émetteur** (radiateur à eau chaude, plancher chauffant…), hauteur du local.
2. **Ratio temporel / surfacique** : 100 % s'il chauffe tout le logement.
3. Relier à la **Génération** (ou « Électrique » pour un émetteur à effet Joule direct).
4. **Mode de gestion** et **θ départ** : régler selon l'émetteur réel (plancher chauffant ou radiateurs basse
   température : départ bas ; un départ à 60 °C pénalise la PAC).
5. **Circulateur**, longueurs de réseau hors et dans le volume chauffé.

![Figure 47 — émetteur : radiateurs à eau reliés à la génération, régulation, circulateur](img/v6_emetteur.png){width=11cm}

## 11.4 Émetteur ECS (niveau Groupe)

**Nombre de maisons desservies** : 1 ; répartition **mélangeurs / mitigeurs thermostatiques / robinets
électroniques** (%) ; **Type d'appareils sanitaires** (baignoire, douche) ; distribution (bras morts) : diamètre,
longueur hors volume chauffé ; **Liens génération** : la génération ECS.

![Figure 48 — émetteur ECS](img/v6_ecs.png){width=11cm}

## 11.5 Assemblage de ventilations (niveau Groupe)

**Type d'assemblage** (bibliothèque, selon l'avis technique et la typologie), **Nombre** ; contrôler les
**débits** (reprise en base / en pointe) ; **Ventilation** = le caisson de la zone ; **Réseau** : classe
d'étanchéité, résistance thermique hors volume chauffé, **part des conduits dans le volume chauffé**.

![Figure 49 — assemblage de ventilations : débits, caisson, réseau](img/v6_assemblage.png){width=11cm}

> **Piège :** une même bouche dans deux assemblages fait échouer le calcul ; ne jamais baisser les débits sous
> les débits réglementaires.

> **Raccourci :** en maison individuelle, l'assemblage, les bouches, les entrées d'air et le caisson peuvent être
> créés en une fois par l'outil du fabricant (Aldes, Atlantic, Duco) : voir **Annexe C**.

## 11.6 Photovoltaïque

Si le projet en a : **Système photovoltaïque** (niveau Projet) avec modules, onduleur, surface, orientation et
inclinaison. Sinon, le laisser désactivé (grisé) ou le supprimer.

# Étape 12 — Onglet RE2020 ACV

1. Ruban **Bibliothèque › Associations ACV** : vérifier que **chaque composition, menuiserie et équipement**
   a une fiche INIES associée (FDES de préférence ; les données par défaut sont pénalisantes).
2. Onglet **RE2020 ACV** : compléter les lots hors thermique (fondations, charpente, réseaux, **lot 13 PV**…),
   les données de chantier et les macro-composants proposés.
3. Les données **RSEnv** (étape 10.1) et la **Fiche RSEE** (étape 10.2) alimentent le RSEE.

# Étape 13 — Onglet 3D : contrôle visuel

**Masques**, **Combles**, **Contours**, **Avertissements**, colorisation par **États de surface**, **Plan de
coupe**, choix des **niveaux affichés**. Vérifier : chaque niveau à sa hauteur, toiture fermée, baies à leur
place (pas de baie coupée), débords et masques, couleurs de parois.

![Figure 50 — onglet 3D](img/v6_3d.png){width=16cm}

# Étape 14 — Onglet Calcul : lancer le calcul

![Figure 51 — onglet Calcul › RE Energie : mode, options, version du moteur, lancement](img/v6_calcul.png){width=16cm}

1. Onglet **Calcul**, bouton **RE Energie** (à gauche).
2. **Mode de calcul RE2020 Énergie** :

| Mode | Contenu |
|---|---|
| Th-B | Bbio seul |
| Th-D | DH seul |
| Th-DC | DH puis consommations |
| **Th-DBC** | **DH, Bbio et consommations : calcul complet (par défaut)** |
| Th-DB systèmes fictifs | DH et Bbio sans systèmes (attestation de dépôt de PC) |

3. **Options de sensibilité** : « Non » pour un calcul normal (les études de sensibilité servent à trouver
   les leviers, elles sont longues).
4. **Options de calcul** : laisser décochés « modèle simplifié de pont thermique » (défavorable) et les
   « ignorer les masques… » ; laisser **cochée** « Grouper les parois et les fenêtres identiques ».
5. **Version moteur** : la plus récente proposée (**2026.E1.0.0** ici).
6. **Lancer le calcul à partir du projet**, puis nommer la variante et ajouter un commentaire.
7. Lire les **messages de contrôle** : **rouge** = erreur, le calcul s'arrête (corriger et relancer) ;
   **orange** = avertissement, à lire (souvent une saisie oubliée) ; **vert** = information ; **bleu** = la
   fiche RSET ne sera pas complète.
8. Les résultats s'ouvrent dans **Pléiades Résultats** (Bbio, Cep, Cep,nr, DH, Ic énergie face aux maximums,
   déperditions, RSET). L'export **Exporter** (Éditeur, gbXML, IFC, TRNSYS) n'est pas nécessaire pour la RE2020.

Une variante peut être rouverte avec le Modeleur depuis Résultats (clic droit › Ouvrir avec le Modeleur).

# Annexe A — Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Plans ou projet sur un serveur / cloud | Saisie figée | Copier en local |
| DWG récent ou en blocs | Rien n'apparaît, pas d'accroche | Présentation Model, DWG 2007, Décomposer |
| Nord non réglé | Orientations fausses | Plan › Orientation |
| Échelle non vérifiée | Surfaces fausses | Contrôle sur une cote connue |
| Points rouges | « Plan non analysé » | Effacer points et segments |
| Garage dans la partie de bâtiment | Garage compté chauffé | Le laisser hors logement, en espace tampon |
| Mur logement / garage dans le mauvais sens | Isolant du mauvais côté | Sens de la composition |
| Fenêtre de toit posée avec Portes et fenêtres | Baie mal placée | Feuille Toitures |
| Sw ou Tl aberrants | Bbio, DH, article 23 faux | Valeurs fabricant |
| Isolant non certifié sans majoration | U sous-estimé | λ + 15 % |
| « Pièces non zonées » ou « sans pièces » | Calcul impossible | Zonage (étape 9) |
| Articles laissés « Non conforme » | Non-conformité affichée | Bâtiment › Articles |
| Finitions RSEE sur « Autre » | RSEE incomplet / incohérent | Proposition automatique + correction |
| Zone en « Collectif par bâtiment » | RSET faux | Chauffage individuel |
| Emprise / durée de construction à 0 | RSEE incomplet | Bâtiment › Données générales |
| Caractères `/ \ : < > " * ?` dans un nom | Saisie refusée | Renommer |
| Bouche en double entre deux assemblages | Échec du calcul | Une seule bouche par assemblage |
| Débits baissés pour gagner sur le Cep | Non réglementaire | Débits hygiéniques |

# Annexe B — Sources

- Captures : Pléiades **6.26.7.4** (Izuba énergies), projet de maison individuelle du bureau, données client
  masquées.
- Documentation officielle Izuba (docs.izuba.fr) : Modeleur (interface, onglet Plan, compositions par défaut,
  portes et fenêtres, pièces, feuille RE2020, surfaces à exclure), RE2020 Énergie (projet, groupe, lancement des
  calculs), FAQ import DWG.
- Mallette « Découvrir Pléiades » et tutoriels vidéo Izuba (méthode de saisie).
- Documentation Izuba : Assemblage de ventilation (boutons Aldes, Atlantic, Duco, VMI), Ventilation mécanique,
  FAQ « L'outil Aldes ou Atlantic affiche une erreur ».
- Textes : arrêté du 4 août 2021 (exigences RE2020), méthode Th-BCE 2020, règles Th-Bât.

# Annexe C — Méthode rapide : ventilation par les outils fabricants

**But :** au lieu de créer à la main les bouches, les entrées d'air, l'assemblage et le caisson, on lance depuis
Pléiades l'outil de sélection du fabricant. Il calcule les débits selon son **avis technique**, choisit le caisson
et renvoie tout dans le projet. Environ 5 minutes au lieu de 20 à 30.

**Quand l'utiliser :** maison individuelle (zone à usage d'habitation) en VMC **simple flux hygroréglable**
(Hygro A ou B), quand le fabricant est connu (notice, CCTP) ou qu'on cherche une solution type. Le produit
retenu doit être celui qui sera posé : on saisit **son** avis technique, pas un autre.

## C.1 Les boutons fabricants

Ils sont dans **RE2020 Énergie › Zone › Groupe › Assemblage de ventilations**, à droite du champ **Nombre**.

| Bouton | Outil | Usage |
|---|---|---|
| Carré bleu | **Aldes — Selector poWair** | Habitat uniquement ; bouches, entrées d'air et caisson |
| Rond multicolore | **Atlantic** | Bouches, entrées d'air et caisson selon les avis techniques Atlantic |
| Vert | **Duco Logic** | Simple flux **Hygro B** en maison individuelle uniquement |
| VMI (selon version) | Outil VMI | MI simple flux Hygro A/B (DTU 68.3, Uniclima) ; rapport PDF |

![Figure 52 — assemblage de ventilations : les boutons fabricants à droite de « Nombre » (ventilation encore vide)](img/v6_vent_boutons.png){width=11cm}

Sur la **ventilation mécanique** (niveau Zone), d'autres boutons (Atlantic, France Air, Aldes) dimensionnent
**le caisson seul** d'après des bouches déjà saisies. En maison individuelle, partir de **l'assemblage** pour
récupérer l'avis technique complet.

## C.2 Préparer avant de cliquer (sinon l'outil part sur de fausses données)

L'outil lit la **description du logement** dans le projet. Elle doit être juste **avant** de l'ouvrir.

1. **Zonage précis (étapes 6 et 9)** : une seule partie de bâtiment de type Appartement/logement ; chaque pièce
   avec le bon **usage** (cuisine, séjour, chambre, salle de bains, salle d'eau, WC, cellier) ; garage hors
   logement. Un WC oublié ou une salle d'eau nommée « Rangement » change les débits.
2. **Groupe › Calculette des débits** (étape 10.4) renseignée : c'est elle qui donne le **type de logement**
   (T1 à T7 = nombre de pièces principales) et les nombres de **bains, WC, bain + WC, salles d'eau / celliers**.
3. **Compter soi-même sur le plan** et noter : type (Tn), nombre de salles de bains, de WC séparés, de
   salles de bains avec WC, de salles d'eau et celliers ventilés. On comparera avec ce que l'outil affiche.
4. Connaître si possible l'**emplacement du caisson** (combles, garage = espace tampon, volume chauffé) et les
   **longueurs de gaines** approximatives.

## C.3 Pas à pas avec Aldes (Selector poWair)

1. Sélectionner **Assemblage de ventilations 1**, cliquer le **carré bleu Aldes**.
2. Si l'assemblage est déjà lié à un caisson, Pléiades prévient : *« L'assemblage est déjà lié à une ventilation
   mécanique. Celle-ci sera également remplacée. »* → **OK** (l'ancien caisson sera remplacé).

![Figure 53 — confirmation de remplacement de la ventilation existante](img/v6_vent_confirm.png){width=11cm}

3. **Selector poWair** s'ouvre : vérifier le fil d'Ariane **Métier : Habitat individuel** › **Système** (ex.
   **Simple flux, BDH Hygro B**) › **Données de base**. Revenir en arrière si le système n'est pas le bon.
4. **Description du logement** : contrôler **Type** (ex. T6), **Bain**, **WC**, **BainWC**, **Sde / Cellier**
   par rapport au comptage du C.2. Corriger ici si besoin, **et** corriger ensuite le zonage dans Pléiades.
5. **Formulaire de calcul de pertes de charge** : une ligne par pièce de service (cuisine, bain, WC, salle
   d'eau / cellier) avec type de conduit, **longueur** et **nombre de coudes**. Les valeurs par défaut (flexible
   renforcé, 3 m, 0 coude) sont optimistes : mettre les longueurs réelles si on les connaît. Garder **Taux de
   fuite 12 %** (valeur par défaut) sauf mesure.
6. **Valider les débits** : l'écran **Débits et pressions** affiche débits minimum, intermédiaire, maximum, le
   **débit conso min** (ici 140 m³/h) et la somme des débits des branches. Flèche **>** pour continuer.

![Figure 54 — Selector poWair : description du logement et pertes de charge par pièce](img/v6_vent_aldes1.png){width=16cm}

![Figure 55 — Selector poWair : débits et pressions (tous non fuités)](img/v6_vent_aldes2.png){width=16cm}

7. **Résultats** : caissons compatibles triés **sur la consommation** (W-ThC). Prendre le moins consommateur
   **dont la courbe passe au-dessus du point de fonctionnement** (point rouge au débit max), puis
   **Valider ce ventilateur**.

![Figure 56 — résultats : courbe débit-pression du caisson et points de fonctionnement](img/v6_vent_aldes3.png){width=16cm}

8. Retour dans Pléiades : un **nouveau type d'assemblage** (ex. « Assemblage de ventilations 3 ») est affecté,
   le **caisson** apparaît au niveau **Zone** (ex. EasyHOME Hygro Compact Premium HP+) et il est lié dans
   **Ventilation mécanique**. Débits repris en base / en pointe et modules d'entrées d'air remplis.

![Figure 57 — après import : caisson créé dans la Zone et lié à l'assemblage](img/v6_vent_resultat.png){width=16cm}

## C.4 Contrôles après import (obligatoires)

Izuba le rappelle : les DLL des fabricants ont parfois de petits bugs, **toujours vérifier** le résultat.

1. **Assemblage** : débits **reprise en base / en pointe** et **modules** cohérents avec l'écran Débits de l'outil
   (ici 140 / 140 m³/h et 145).
2. **Caisson (niveau Zone)** : **Emplacement** — « Hors espace tampon » par défaut ; choisir l'espace tampon
   (garage) si le caisson y est ; **Nombre = 1**.

![Figure 58 — caisson importé : emplacement et nombre à vérifier](img/v6_vent_caisson.png){width=11cm}

3. **Réseau** (dans l'assemblage, l'outil n'y touche pas) : **classe d'étanchéité** « Défaut » sauf mesure
   sur site (A, B, C) ; **résistance thermique hors volume chauffé** (0,6 m²·K/W par défaut, à adapter à la gaine
   isolée prévue) ; **part des conduits dans le volume chauffé** (25 % par défaut : plutôt 0 à 10 % si caisson et
   gaines en combles perdus).
4. **Un seul caisson** dans la zone et **un seul assemblage** par groupe : supprimer les anciens s'ils restent
   dans l'arborescence (sinon bouches en double = échec du calcul).
5. Garder une **capture ou le PDF de l'écran Résultats** de l'outil (référence du caisson, débits) dans le dossier
   de l'étude : c'est le justificatif de la saisie.

## C.5 Quand l'outil refuse : configuration hors avis technique

Chaque outil ne connaît que les configurations de **son avis technique**. Exemple : maison **F6 avec 1 salle de
bains, 3 WC et 2 salles d'eau** → Duco Logic affiche *« Configuration de logement inconnue — Analyse
impossible »* ; Atlantic affiche *« Certaines configurations de logement sont incorrectes »*.

![Figure 59 — Duco Logic : choix du système (simple flux Hygro A ou B ; double flux pas encore disponible)](img/v6_vent_duco1.png){width=16cm}

![Figure 60 — Duco Logic : configuration refusée, l'analyse est impossible](img/v6_vent_duco2.png){width=16cm}

Que faire, dans l'ordre :

1. **Revérifier le comptage** (C.2) : une erreur de zonage est la cause la plus fréquente.
2. Essayer **un autre fabricant** dont l'avis technique couvre la configuration (ici Aldes l'accepte).
3. Sinon, **saisie manuelle** (étape 11.5) avec les valeurs de l'avis technique du produit prescrit.
4. L'outil Atlantic peut rester bloqué sur une configuration refusée : choisir une configuration valide ou le
   fermer par le **Gestionnaire des tâches**.

## C.6 Si l'outil ne s'ouvre pas ou affiche une erreur

1. Fermer Pléiades.
2. Supprimer les dossiers **C:\\ProgramData\\DLLAldes**, **DLLAtlantic2018** et **DLLAtlantic3012** (ils sont
   recréés au prochain lancement).
3. Si l'erreur persiste : Windows **Heure et langue › Langue et région**, format régional **français** ; dans
   Panneau de configuration › Région › Administration › Modifier les paramètres régionaux, la case **« Bêta :
   utiliser Unicode UTF-8 »** doit être **décochée**.

## C.7 Récapitulatif express

- ☐ Zonage juste : usages des pièces, garage hors logement
- ☐ Groupe › Calculette des débits : type de logement et sanitaires
- ☐ Comptage Tn / bains / WC / salles d'eau fait sur le plan
- ☐ Bon fabricant (celui prescrit) et bon système (Hygro A / B)
- ☐ Description du logement vérifiée dans l'outil
- ☐ Longueurs de gaines réalistes, taux de fuite 12 %
- ☐ Caisson : courbe au-dessus du point de fonctionnement, le moins consommateur
- ☐ Après import : débits, emplacement du caisson, réseau (étanchéité, R, % en volume chauffé)
- ☐ Un seul caisson, un seul assemblage ; anciens supprimés
- ☐ Capture des résultats de l'outil gardée dans le dossier

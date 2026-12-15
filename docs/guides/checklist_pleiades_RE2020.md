---
title: "Checklist avant lancement du calcul RE2020 — Pléiades"
---

<!-- Source de la checklist imprimable. Rendu : python docs/guides/checklist_render.py -->

Projet : ______________________________ Variante : ________________ Date : ___ / ___ / ______

Saisi par : ______________________ Vérifié par : ______________________

Cocher chaque case après vérification **dans Pléiades** (pas de mémoire). Une case qui ne peut pas être cochée : corriger avant de lancer. Les numéros d'étape renvoient au guide « Réaliser une étude RE2020 dans Pléiades ».

## 1. Projet et données administratives (étapes 1 et 11.2)

- Nom du projet et nom de la variante renseignés | Fichier › Informations du projet
- Modules affichés : RE2020 Énergie (+ ACV si demandé), rien d'autre | Informations du projet
- Département et commune du chantier corrects | RE2020 › Projet
- Altitude **réelle** du terrain (pas une tranche) | RE2020 › Projet
- Zone littorale cochée seulement si < 10 km de la mer | RE2020 › Projet
- N° de PC au format codifié, ou case « en cours » cochée | RE2020 › Projet
- Référence cadastrale sur 9 caractères (ex. 000 0A 0888) | RE2020 › Projet
- Date de dépôt du PC renseignée (elle fixe les seuils) | RE2020 › Bâtiment
- Maître d'ouvrage, bureau d'études, adresse renseignés | RE2020 › Projet

## 2. Bibliothèque projet (étape 2)

- Chaque composition a un U cohérent avec la notice (ordre ext. → int. respecté) | Bibliothèque › Parois
- Isolant non certifié : λ majoré de 15 % | Bibliothèque › Parois
- Onglet Données RT/RE rempli pour les parois (origine des données de l'isolant, épaisseur) | Bibliothèque › Parois
- Mur lourd / cloison légère correctement choisi | Bibliothèque › Parois
- Menuiseries : Uw, Sw et TL du fabricant ou calculés, été et hiver, avec et sans protection | Bibliothèque › Menuiseries
- Un Sw ou une TL aberrants n'existent pas (vitrage clair : Sw ≈ 0,40–0,55, TL ≈ 0,5–0,7) | Bibliothèque › Menuiseries
- Protections solaires (volets, BSO) créées avec leur mode de gestion | Bibliothèque › Menuiseries
- Portes : entrée, garage, porte vers local non chauffé | Bibliothèque › Menuiseries
- Ponts thermiques importés (Th-Bât) ; valeurs sous avis technique avec référence au dossier | Bibliothèque › Ponts thermiques
- ACV : chaque composant a une fiche associée (DED ou FDES) | Bibliothèque › Associations ACV

## 3. Données de construction par défaut (étape 3)

- Compositions par défaut = les plus présentes sur le projet | Généralités › Données de construction
- Contact du plancher bas : vide sanitaire ou sol (+ conductivité du sol) | Données de construction
- Contact de la toiture : comble ou extérieur | Données de construction
- Menuiserie, porte et ponts thermiques par défaut choisis | Données de construction

## 4. Plan et géométrie (étapes 4 à 6)

- Fond de plan copié **en local** (pas sur serveur ni cloud) | Plan › Fond de plan
- Nord réglé d'après le plan de masse | Plan › Environnement › Orientation
- Échelle vérifiée sur une cote connue | Plan
- Hauteurs sous dalle de chaque niveau = coupe | Plan › Gestionnaire de niveaux
- Barre d'état « **Plan analysé** » à **tous** les niveaux | Plan (barre d'état)
- Aucun point ou segment rouge restant | Plan
- Murs extérieurs tracés au nu intérieur ; cloisons à l'axe | Plan
- Étages calés sur le niveau inférieur (pas de décalage en 3D) | 3D
- Combles : forfaitaires (contact comble) **ou** dessinés en mode Toiture, pas les deux | Plan › Toitures
- Pans de toiture : contact **extérieur** pour la couverture | Plan › Toitures
- Fenêtres de toit saisies dans la feuille Toitures | Plan › Toitures
- Débords de toiture / casquettes saisis | Plan › Casquettes

## 5. Parois, menuiseries, pièces (étapes 7 à 9)

- Plan de repérage : chaque paroi a la bonne composition | Plan › Plan de repérage
- Sens des compositions dissymétriques (mur logement / garage : isolant côté chauffé) | Plan › Sens de la composition
- Contacts particuliers corrigés (garage sur terre-plein, paroi enterrée, mitoyen) | Plan › Changer le contact
- Menuiseries en **cotes tableau**, allèges et retraits corrects | Plan › Portes et fenêtres
- Aucune menuiserie coupée par un point (pas de menuiserie rouge) | Plan / 3D
- Surface des baies ≥ 1/6 de la Sref (sinon calcul d'autonomie en lumière naturelle) | Contrôle manuel
- Toutes les pièces nommées avec leur usage | Plan › Usage des pièces
- Pièces du logement dans la même partie de bâtiment ; garage et combles hors logement | Plan › Parties de bâtiment
- Masques proches définis et non accolés au bâtiment | Plan › Pièces spéciales
- Masques lointains saisis si relief > 10° | Généralités › Horizon

## 6. Ponts thermiques (étape 10)

- Liaisons verticales vérifiées (angles, refends) | Plan › Ponts thermiques
- Liaisons horizontales vérifiées (plancher bas, intermédiaire, haut) | Plan › Ponts thermiques
- Pas de pont sur cloison légère, entre deux locaux non chauffés, ni comble perdu / extérieur | Plan › Ponts thermiques
- Pas de doublon (porte-à-faux, balcons : deux parties seulement) | Plan › Ponts thermiques
- ψ planchers intermédiaires / murs ≤ 0,60 W/(m·K) | Plan › Ponts thermiques
- Ratio ψ moyen ≤ 0,33 W/(m²·K) (vérifié au calcul) | Résultats

## 7. Zonage RE2020 (étape 11)

- Aucune pièce dans « Pièces non zonées » | RE2020 › arborescence
- Une zone « maison individuelle », un groupe (sauf partie climatisée) | RE2020 › Zone / Groupe
- Espaces tampons créés (garage, combles…) avec leur type ; coefficient b calculé | RE2020 › Bâtiment
- Locaux de sommeil (chambres) définis | Plan › feuille RE2020
- Locaux à occupation passagère (WC, SdB, entrée) définis | Plan › feuille RE2020
- Surfaces à exclure (trémies, gaines) ; tampons **pas** exclus une 2e fois | Plan › feuille RE2020
- Surface de combles < 1,80 m calculée | Plan › feuille RE2020
- SHAB et volume cohérents avec les plans (écart < 2 %) | RE2020 › Groupe
- Zone : nombre de logements, caractère traversant | RE2020 › Zone
- Groupe : Q4Pa-surf = 0,60 m³/(h·m²) (ou valeur mesurée justifiée) | RE2020 › Groupe
- Groupe : débits de ventilation ≥ débits réglementaires (jamais baissés) | RE2020 › Groupe
- Groupe : exposition au bruit (BR), climatisé ou non (CE1), inertie | RE2020 › Groupe

## 8. Systèmes (étape 12 — calcul complet Th-DBC)

- Génération (PAC, chaudière…) au niveau Bâtiment, performances fabricant | RE2020 › Bâtiment
- Émetteur de chauffage au niveau Groupe, **relié** à la génération | RE2020 › Groupe
- Émetteur d'ECS au niveau Groupe, relié à la génération ; ballon et emplacement | RE2020 › Groupe
- Réseaux de distribution renseignés (longueurs, isolation, volume chauffé ou non) | RE2020 › Groupe
- Ventilation : assemblage (entrées d'air + bouches) au Groupe, caisson à la Zone | RE2020 › Groupe / Zone
- Aucune bouche en double entre deux assemblages | RE2020 › Groupe
- Refroidissement saisi seulement si le groupe est climatisé | RE2020 › Groupe
- Photovoltaïque, éclairage, auxiliaires le cas échéant | RE2020 › Bâtiment
- (Dépôt de PC sans systèmes : mode « Th-DB systèmes fictifs ») | Calcul

## 9. Juste avant de cliquer (étape 14)

- Vue 3D relue niveau par niveau (toiture masquée) | 3D
- Projet enregistré | Fichier › Enregistrer
- Mode de calcul choisi (Th-DBC = complet ; Th-DB systèmes fictifs = PC) | Calcul
- « Modèle simplifié de pont thermique » **décoché** pour le calcul final | Calcul › Options
- Nom de la variante + commentaire de ce qui a changé | Calcul
- Dernière version du moteur | Calcul

## 10. Après le calcul

- Aucun message **rouge** (erreur) | Messages de contrôle
- Chaque message **orange** lu et justifié | Messages de contrôle
- Pas de message **bleu** (sinon pas de RSET) | Messages de contrôle
- Bbio, Cep, Cep,nr, DH, Ic énergie comparés aux maximums ; articles vérifiés | Résultats › Synthèse
- RSET généré et archivé avec la variante | Résultats

---
title: "Checklist avant lancement du calcul RE2020 — Pléiades 6"
---

<!-- Source de la checklist imprimable. Rendu : python docs/guides/checklist_render.py -->

Projet : ______________________________ Variante : ________________ Date : ___ / ___ / ______

Saisi par : ______________________ Vérifié par : ______________________

Cocher chaque case après vérification **dans Pléiades** (pas de mémoire). Une case qui ne peut pas être cochée : corriger avant de lancer. Les numéros d'étape renvoient au guide « Réaliser une étude RE2020 dans Pléiades » (version Pléiades 6.26).

## 1. Projet et modules (étapes 1-2)

- Projet enregistré en .plxm sur le poste (pas sur serveur ni cloud) | Fichier › Enregistrer sous
- Nom du projet et nom de la variante renseignés | Modules
- Modules : RE2020 Énergie et RE2020 ACV seulement | Modules

## 2. Défauts (étape 3)

- Compositions par défaut = les plus présentes (paroi ext., int., planchers, toiture) | Défaut
- Contact plancher bas : vide sanitaire ou sol (λ sol = 2) | Défaut › Contacts
- Contact plancher haut : comble ventilé ou extérieur | Défaut › Contacts
- Fenêtre et porte par défaut + ψ appui, seuil, linteau, tableau | Défaut › Menuiseries
- Allège, retrait (ou nu intérieur) et dimensions par défaut = projet | Défaut › Menuiseries
- Ponts thermiques par défaut cohérents avec ITE / ITI et rupteurs | Défaut › Ponts thermiques

## 3. Bibliothèque (étape 4)

- Une composition par paroi réelle (mur ext., mur sur garage, cloison, planchers, toiture) | Bibliothèque › Compositions
- Couches ext. → int. ; R total cohérent avec la notice | Caractéristiques thermiques
- Mur lourd / cloison légère bien choisi | Caractéristiques thermiques
- Données RT/RE : type, nature, système (ITE / ITI), origine de l'isolant | Données RT/RE
- Isolant non certifié : λ majoré de 15 % | Composition
- Onglet ACV de chaque composition rempli (fiche INIES par couche, éléments supplémentaires) | Composition › ACV
- Menuiseries : Uw, Tl, Sw hiver et été, sans et avec protection | Fenêtres/Portes › Global
- Pas de Sw ou Tl aberrant (vitrage clair : Sw ≈ 0,40-0,55, Tl ≈ 0,5-0,7) | Fenêtres/Portes › Global
- Protection (volet, BSO) et mode d'ouverture choisis | Fenêtres/Portes › Global
- Type de menuiserie, Ug, sources Ug / Uw, vitrage renseignés | Fenêtres/Portes › Données RT/RE
- Portes : entrée, garage, vers local non chauffé | Fenêtres/Portes
- Aucun caractère / \ : < > " * ? dans les noms | Bibliothèque
- Ponts thermiques importés ; avis techniques référencés | Ponts thermiques linéiques
- PAC / ballon, émetteurs, caisson, assemblage, PV importés | Chauffage / Ventilations / PV

## 4. Plan et géométrie (étape 5)

- Niveaux nommés ; hauteur sous dalle = coupe ; sous-sol coché si enterré | Plan › Gestion niveaux
- DWG en présentation Model, calques utiles seulement | Plan › Importer
- Nord réglé d'après le plan de masse | Plan › Orientation
- Échelle vérifiée sur une cote connue | Plan
- Étages calés sur le RDC | Plan › Ajuster / 3D
- « **Plan analysé** » à **tous** les niveaux, aucun point rouge | Barre d'état

## 5. Pièces et parois (étapes 6-7)

- Pièces du logement dans la partie de bâtiment (type Appartement) ; garage hors | Plan › cube rouge
- Usage de chaque pièce défini, noms automatiques | Plan › cube jaune › Usages
- Cuisine ouverte, trémie, vide : statut « séparateur » | Plan › Statut des murs
- Chaque paroi a la bonne composition (couleurs vérifiées) | Plan › Changement de composition
- Sens des compositions dissymétriques (mur logement / garage) | Plan › Sens
- Surfaces des pièces = plans (axe des murs, accroche) | Plan › Axe des murs
- Contacts particuliers (sol, vide sanitaire, mitoyen, comble) | Plan › Changement de contact
- Baies en cotes tableau ; allèges, retraits, types relus dans la liste groupée | Plan › Portes et fenêtres
- Aucune baie coupée par un point (pas de baie rouge) | Plan / 3D
- Surface des baies ≥ 1/6 de la SHAB | Article 23.2
- Débords, balcons, brise-soleil saisis | Plan › Masques intégrés
- Trémies, gaines, hauteur < 1,80 m exclues de la SHAB ; garage pas exclu en double | Plan › Surfaces à exclure

## 6. Toitures et ponts thermiques (étape 8)

- Toiture : terrasse / combles par défaut, ou pans dessinés (contact extérieur) | Feuille Toitures
- Fenêtres de toit saisies dans la feuille Toitures | Feuille Toitures
- Hauteurs de dalles cohérentes avec la coupe | Feuille Hauteur dalles
- Ponts verticaux (angles, refends) puis horizontaux vérifiés | Feuille Ponts thermiques
- Pas de pont sur cloison légère ni entre deux locaux non chauffés | Feuille Ponts thermiques
- ψ plancher intermédiaire / mur ≤ 0,60 ; ratio ψ ≤ 0,33 | Feuille Ponts thermiques

## 7. Zonage (étape 9)

- Toutes les pièces chauffées dans le Groupe ; garage dans l'espace tampon | Feuille RE2020 › Zonage
- Locaux de sommeil et occupation passagère définis | Feuille RE2020
- Rien sous « Pièces non zonées » | RE2020 Énergie › arborescence
- Aucun libellé rouge « sans pièces » (Bâtiment, Zone, Groupe) | RE2020 Énergie

## 8. RE2020 Énergie : Projet, Bâtiment, Zone, Groupe (étape 10)

- Département (zone climatique), littoral, altitude réelle | Projet
- Adresse via la base nationale : code postal, INSEE, id BAN | Projet › Opération
- Référence cadastrale (ou parcelle non cadastrée) | Projet › Opération
- Maître d'ouvrage, maître d'œuvre, BET thermique remplis | Projet › Données administratives
- RSEnv : avancement, type de sol, zone sismique | Projet › Données RSEnv
- BR, usage maison individuelle, construction neuve, nb de niveaux | Bâtiment
- Emprise au sol et durée de construction ≠ 0 | Bâtiment › Fiche RSEE › Données générales
- Structure : porteuse, matériaux, fondation, plancher, toiture | Bâtiment › Fiche RSEE › Structure
- Finitions : aucune liste sur « Autre » sans raison ; isolants = compositions | Bâtiment › Fiche RSEE › Finitions
- Articles manuels lus et passés « Conforme » (aucun « Non conforme ») | Bâtiment › Articles
- 1 logement ; usage maison individuelle ; occupants ; dérogation Ic décochée | Zone
- Mode de production de chauffage : **Chauffage individuel** | Zone
- Débit d'air en occupation par la calculette (jamais baissé) | Groupe
- Q4Pa-surf ≤ 0,60 (à mesurer en fin de chantier) | Groupe
- Climatisation cochée seulement si climatisé | Groupe
- Inertie et géométrie automatiques ; SHAB = plans (écart < 2 %) | Groupe
- Espace tampon : type de local (garage…), b calculé | Espace tampon

## 9. Systèmes (étape 11)

- Génération : PAC / chaudière, appoint, ballon ECS (case cochée), emplacement | Génération
- Caisson de ventilation à la Zone, emplacement | Zone › caisson
- Émetteur de chauffage relié à la génération ; θ départ selon l'émetteur réel | Groupe › Émetteur
- Émetteur ECS relié à la génération ; appareils sanitaires ; distribution | Groupe › Émetteur ECS
- Assemblage : bon type, débits contrôlés, caisson relié, réseau | Groupe › Assemblage
- Aucune bouche en double entre deux assemblages | Groupe
- PV saisi si présent, sinon désactivé | Projet › Système photovoltaïque

## 10. ACV (étape 12)

- Associations ACV : chaque composant a une fiche (FDES de préférence) | Bibliothèque › Associations ACV
- Lots hors thermique complétés (fondations, réseaux, lot 13 PV…) | RE2020 ACV

## 11. Juste avant de cliquer (étapes 13-14)

- 3D relue niveau par niveau (masques, combles, avertissements) | 3D
- Projet enregistré | Fichier › Enregistrer
- Mode **Th-DBC** (ou Th-DB systèmes fictifs pour un PC sans systèmes) | Calcul › RE Energie
- Options de sensibilité : Non | Calcul › RE Energie
- Modèle simplifié de pont thermique **décoché** ; « grouper parois identiques » coché | Calcul › Options
- Version moteur la plus récente (2026.E1.0.0 ou ultérieure) | Calcul › RE Energie
- Nom de variante + commentaire de ce qui a changé | Calcul

## 12. Après le calcul

- Aucun message **rouge** | Messages de contrôle
- Chaque message **orange** lu et justifié | Messages de contrôle
- Pas de message **bleu** (sinon RSET incomplet) | Messages de contrôle
- Bbio, Cep, Cep,nr, DH, Ic énergie comparés aux maximums | Résultats
- RSET / RSEE générés et archivés avec la variante | Résultats

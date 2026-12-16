---
title: "Checklist express avant calcul RE2020 — Pléiades 6"
---

<!-- Source de la checklist imprimable. Rendu : python docs/guides/checklist_render.py -->

Projet : ______________________________ Variante : ________________ Date : ___ / ___ / ______

Saisi par : ______________________ Vérifié par : ______________________

Uniquement les points indispensables : chaque case non cochée bloque le calcul ou fausse nettement le résultat. Détail de chaque point dans le guide « Réaliser une étude RE2020 dans Pléiades ».

## 1. Projet et bibliothèque

- Modules : RE2020 Énergie et RE2020 ACV seulement | Modules
- Compositions : couches ext. → int., R cohérent avec la notice ; ITE / ITI et origine de l'isolant (non certifié : λ +15 %) | Bibliothèque › Compositions
- Menuiseries : Uw, Sw, Tl fabricant (pas de valeur aberrante), protection et ouverture | Bibliothèque › Fenêtres/Portes

## 2. Plan

- Nord réglé et échelle vérifiée sur une cote connue | Plan › Orientation
- Hauteurs sous dalle = coupe | Plan › Gestion niveaux
- « Plan analysé » à tous les niveaux | Barre d'état
- Logement en partie de bâtiment, garage hors ; usage de chaque pièce défini | Plan › cubes rouge / jaune
- Bonne composition sur chaque paroi (mur sur garage compris, dans le bon sens) | Plan › Composition, Sens
- Contacts : sol / vide sanitaire, combles, mitoyen | Plan › Contacts
- Baies en cotes tableau, allèges justes ; surface de baies ≥ 1/6 SHAB | Plan › Portes et fenêtres
- Trémies et parties < 1,80 m exclues de la SHAB | Plan › Surfaces à exclure
- Ponts thermiques vérifiés ; ψ plancher intermédiaire ≤ 0,60 | Feuille Ponts thermiques
- Toutes les pièces zonées, garage en espace tampon ; aucun « non zoné » ni « sans pièces » | Feuille RE2020 / arborescence

## 3. RE2020 Énergie

- Projet : département, altitude réelle, adresse via la base nationale | Projet
- Bâtiment : emprise et durée de construction ≠ 0 ; Structure et Finitions remplies (pas « Autre ») | Bâtiment › Fiche RSEE
- Articles : aucun « Non conforme » | Bâtiment › Articles
- Zone : mode de production « Chauffage individuel » | Zone
- Groupe : débits par la calculette, Q4Pa-surf ≤ 0,60, SHAB = plans | Groupe
- Génération (PAC + ballon ECS) ; émetteur et émetteur ECS reliés à la génération | Génération / Groupe
- Caisson VMC à la Zone ; assemblage au Groupe relié au caisson | Zone / Groupe

## 4. Calcul

- 3D relue niveau par niveau ; projet enregistré | 3D
- Th-DBC ; modèle simplifié de pont thermique décoché ; moteur le plus récent | Calcul › RE Energie
- Après calcul : aucun message rouge, chaque message orange lu | Messages de contrôle

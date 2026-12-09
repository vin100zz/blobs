# Blobs

Jeu d'artillerie au tour par tour, en 2D vue de côté. Des équipes de blobs en pâte à modeler s'affrontent sur une île au terrain entièrement destructible.

## Lancer

Ouvrir `index.html` dans un navigateur. Il n'y a rien à installer : le jeu tient dans ce seul fichier. Seules les polices viennent de Google Fonts.

## Partie

- 2 à 4 équipes de 2 à 6 blobs, chacune jouée par un humain (sur le même écran) ou par l'ordinateur (débutant ou coriace).
- Quatre paysages tirés au hasard : Prairie, Désert, Banquise, Volcan (de la lave à la place de la mer).
- Le terrain change à chaque partie : collines, grottes, îles flottantes, arbres. Chaque explosion le creuse.
- Un tour dure 30 à 90 s ; après un tir, quelques secondes pour se mettre à l'abri. Le vent change à chaque tour.
- Un blob blessé pendant son tour le termine. Une chute trop haute blesse, un blob qui tombe à l'eau est perdue.
- Mines et barils explosifs dès le départ, caisses parachutées (soin ou arme) entre les tours, et en option la mer qui monte après 10 tours.

## Armes

Bazooka (dévié par le vent), missile guidé, grenade (mèche de 1 à 5 s), grenade à fragments, fusil à pompe (deux coups), mitraillette, batte, dynamite, mine, frappe aérienne, téléporteur, poutre, passer son tour.

## Commandes

| Touche | Action |
|---|---|
| ← → | Marcher |
| Entrée | Sauter en avant |
| Retour arrière | Salto arrière |
| ↑ ↓ | Viser (tourner la poutre) |
| Espace, maintenu | Doser la puissance, tirer au relâchement |
| 1 à 5 | Mèche des grenades |
| Tab ou clic droit | Choisir une arme |
| Clic | Cible du missile, de la frappe aérienne, du téléporteur, de la poutre |
| Glisser | Déplacer la vue |
| Molette, + −, pincer | Zoomer (la molette zoome sous le curseur) |
| Échap, M | Pause, son |

Sur téléphone et tablette, des boutons à l'écran remplacent le clavier.

La caméra suit les projectiles en vol et ne se recentre sur un blob qu'au changement de joueur.

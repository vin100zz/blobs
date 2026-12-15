# Blobs

Jeu d'artillerie au tour par tour, en 2D vue de côté. Des équipes de blobs en pâte à modeler s'affrontent sur une île au terrain entièrement destructible.

## Lancer

**Jouer en ligne : https://vin100zz.github.io/blobs/**

Ou ouvrir `index.html` dans un navigateur. Il n'y a rien à installer : le jeu tient dans ce seul fichier. Seules les polices viennent de Google Fonts.

## Partie

- 2 à 4 équipes de 2 à 6 blobs, chacune jouée par un humain (sur le même écran) ou par l'ordinateur (débutant ou coriace).
- Quinze paysages, choisis ou tirés au hasard. Chacun a son sol, son horizon, son ciel, ses décors, et parfois sa règle :
  - **Prairie** : herbe épaisse, fleurs, champignons, arbres verts ou roux, moulin à l'horizon, papillons.
  - **Désert** : grès en strates et sable fin, plateaux et dunes au fond. Vent plus fort, tempête de sable quand il souffle.
  - **Banquise** : épaisse couche de neige sur la glace, stalactites, glaciers, icebergs, flocons. **La glace glisse** : un blob qui marche ou atterrit continue sur sa lancée.
  - **Volcan** : basalte veiné de lave, grand volcan fumant au fond, braises. **Éruptions** : de temps en temps, entre deux tours, il pleut des rochers de lave.
  - **Jungle** : terre rouge moussue, fougères, palmiers, canopée dans la brume. **Lianes** : elles pendent sous les surplombs et amortissent les chutes ; les explosions les coupent.
  - **Mars** : sol rouille en strates, cristaux, deux lunes, poussière. **Gravité réduite** ; un gouffre de poussière remplace la mer.
  - **Lune** : régolithe gris criblé de cratères, la Terre dans un ciel étoilé. **Gravité très faible, pas de vent.**
  - **Plage** : sable doré à coraux, coquillages, crabes, palmiers et parasols, îles au large. **Marée** : la mer monte d'un tour sur deux.
  - **Bonbons** : génoise fourrée, glaçage qui coule, vermicelles, sucettes et sucres d'orge, lac de chocolat. Les explosions font des **confettis**.
  - **Fond marin** : sable et récifs, coraux, algues, rayons de lumière, poissons. **Tout est freiné par l'eau** (tirs, chutes), et l'abysse remplace la mer.
  - **Cimetière** : tombes, citrouilles, manoir sous la pleine lune, chauves-souris, marais toxique. **Brouillard** sur le bas de la carte.
  - **Cristaux** : roche sombre veinée de cristaux lumineux, champignons phosphorescents. **Les balles ricochent** une fois sur les cristaux.
  - **Automne** : arbres roux, tapis de feuilles, citrouilles ; les feuilles volent avec le vent.
  - **Cuisine** : pain de mie à croûte, raisins secs, boîtes de conserve et tasses, placards et fenêtre au fond, l'évier en guise de mer.
  - **Chantier** : briques et béton, poteaux de poutrelles, cônes, grues et immeubles. **Plus de poutres** au départ et dans les caisses.
- Le terrain change à chaque partie : collines, grottes, îles flottantes, arbres. Chaque explosion le creuse.
- Onze cartes au choix, ou tirées au hasard. Le menu montre un aperçu de chacune, aux couleurs du paysage choisi :
  - **Île unique** : la carte classique, collines, grottes et îles flottantes.
  - **Deux îles** : deux camps séparés par un bras de mer.
  - **Archipel** : quatre ou cinq îlots escarpés.
  - **Vallée** : deux hauteurs dominant un fond de vallée.
  - **Montagne** : un grand pic au centre, souvent percé d'un tunnel.
  - **Plateformes** : trois étages de dalles suspendues au-dessus d'une plaine.
  - **Pitons** : de hautes colonnes de roche sur une plaine.
  - **Caverne** : un plafond hérissé de stalactites. Pas de frappe aérienne, et les caisses tombent sous la voûte.
  - **Labyrinthe** : un bloc creusé de galeries et de puits.
  - **Gruyère** : un bloc criblé de trous ronds.
  - **Îles et pont** : deux falaises reliées par un pont de planches.
- Sur les cartes à galeries ou à étages (Plateformes, Caverne, Labyrinthe, Gruyère), les blobs peuvent démarrer à n'importe quel étage, pas seulement en surface.
- Un tour dure 30 à 90 s ; après un tir, quelques secondes pour se mettre à l'abri. Le vent change à chaque tour.
- Un blob blessé pendant son tour le termine. Une chute trop haute blesse, un blob qui tombe à l'eau est perdu.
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
| ← → ↑ ↓, téléporteur en main | Déplacer la vue, le blob ne bouge pas |
| Glisser | Déplacer la vue |
| Molette, + −, pincer | Zoomer (la molette zoome sous le curseur) |
| Échap, M | Pause, son |

Sur téléphone et tablette, des boutons à l'écran remplacent le clavier.

La caméra suit les projectiles en vol et ne se recentre sur un blob qu'au changement de joueur. Pour une frappe aérienne, elle suit l'avion jusqu'au largage, puis les bombes, et reste sur les dégâts.

Au fusil à pompe, les dégâts du premier coup sont décomptés avant le second : un blob tombé à 0 meurt aussitôt.

## Images

Chaque image de décor sert plusieurs fois : retournée, élargie ou affinée, agrandie, et parfois teintée par un filtre (arbre roux, arbre calciné, sapin sans neige). Les décors qu'aucune planche ne fournit encore (palmier, parasol, sucette, sucre d'orge, rocher, corail, cristal, champignon lumineux, poteau de poutrelles, boîte de conserve, tasse) et les petits décors peints sur le sol (fleurs, champignons, coquillages, os, stalactites, lianes, cônes…) sont dessinés par le code. Ils pourront être remplacés par de nouvelles planches en pâte à modeler.

Les décors (arbre, cactus, sapin, arbre mort), une partie des objets (caisse, trousse de soin, tombe, baril, parachute, poutre), le corps des blobs, les nuages, le soleil, l'avion de la frappe aérienne, les bouffées de fumée, les armes, leurs projectiles (éclats de la grenade à fragments compris), le portail du téléporteur et le sablier de « Passer son tour » viennent de planches d'images rangées dans `assets/`. Les icônes du panneau des armes utilisent les mêmes images, et le portail marque aussi la destination du téléporteur. Restent dessinés par le code : la flamme des roquettes, l'étincelle de la mèche, le clignotement des mines, les étincelles, l'onde de choc des explosions et les bulles.

La planche des armes (`assets/weapons-sheet.png`) a été obtenue de ChatGPT en présentant les armes comme des jouets en pâte à modeler de dessin animé. Le pistolet à bouchon tient lieu de fusil à pompe, le pistolet jouet de mitraillette.

Le relief du terrain vient d'une texture de pâte grise raccordable (`assets/clay-texture.png`). Le script en fait un carreau de 256 px en niveaux de gris, centré sur 128 avec un contraste fixé, et le jeu module la luminosité de chaque pixel du terrain avec ce carreau répété. Les couleurs de chaque paysage restent calculées par le code. Les collines du fond reçoivent le même carreau, plus discret (mode de fusion `soft-light`), qui défile avec elles. La mer (ou la lave) le reçoit aussi, étiré à l'horizontale et dérivant avec les vagues.

Le corps et le bras des blobs, les nuages, le soleil, la fumée et les effets (éclairs des explosions, gouttes, miettes de terre) sont en pâte blanche (`assets/effects-sheet.png` pour les effets). Le jeu les recolore : les blobs à la couleur de leur équipe, les nuages à la couleur de nuage du paysage, le soleil en jaune doré (orange au Volcan) devant une couronne de rayons qui tourne lentement, la fumée à sa couleur. Les explosions empilent un éclair orange et un éclair jaune pâle, des boules de feu (les bouffées de fumée, du jaune à l'orange puis au brun), de la fumée et des miettes à la couleur du terrain. Les éclaboussures prennent la couleur de l'eau. Le ton moyen de la pâte prend cette couleur, les ombres la foncent et les reflets tirent vers le blanc. Le visage des blobs (yeux, humeurs, clignement) reste dessiné par le code.

Après avoir modifié ou ajouté une planche, lancer `python tools/sprites.py` (il faut Pillow et numpy). Le script découpe chaque planche selon sa grille (ou autour de chaque objet quand les objets débordent de la grille, comme sur la planche des armes), réduit les images, les encode en WebP et les inscrit dans `index.html`, entre les marqueurs `sprites:begin` et `sprites:end`. Les planches et leur grille sont déclarées en tête du script.

Les images sont intégrées dans la page plutôt que chargées depuis `assets/`. Le jeu reste ainsi un seul fichier qui s'ouvre directement depuis le disque, et le terrain peut relire les pixels des décors pour calculer les collisions, ce que le navigateur interdit pour une image chargée depuis un fichier local.

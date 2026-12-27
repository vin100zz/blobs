<a href="https://vin100zz.github.io/blobs/"><img src="docs/affiche.jpg" alt="Blobs" width="100%"></a>

# Blobs

Jeu d'artillerie au tour par tour, en 2D vue de côté. Des équipes de blobs en pâte à modeler s'affrontent sur une île au terrain entièrement destructible.

## Lancer

Ouvrir `index.html` dans un navigateur. Il n'y a rien à installer : le jeu tient dans ce seul fichier, polices comprises.

## Jouer hors ligne

Après une première visite en ligne, le jeu s'ouvre aussi sans connexion, par exemple en mode avion. Le navigateur garde une copie de la page sur l'appareil.

Pour l'installer sur un téléphone, ouvrir l'adresse du jeu une fois en ligne, puis :

- **Android (Chrome)** : menu ⋮, puis **Installer l'application** ou **Ajouter à l'écran d'accueil**.
- **iPhone et iPad (Safari)** : bouton Partager, puis **Sur l'écran d'accueil**.

Le jeu s'ouvre alors depuis son icône, en plein écran, comme une application. Sur iPhone, mieux vaut l'installer : Safari efface la copie et la partie sauvegardée d'un site resté une semaine sans visite, ce qu'il ne fait pas pour une application de l'écran d'accueil.

En ligne, le jeu se charge depuis le réseau et la copie est mise à jour à chaque ouverture. Une nouvelle version publiée arrive donc dès la prochaine ouverture avec connexion. Si le réseau ne répond pas dans les quatre secondes, le jeu démarre sur la copie.

Le fichier `sw.js` (service worker) garde la page, le manifeste `manifest.webmanifest` et les icônes. Un fichier ajouté au jeu doit être ajouté à la liste `FILES` de `sw.js` pour rester disponible hors ligne. Une page ouverte depuis le disque n'utilise pas de service worker. Elle n'a de toute façon rien à télécharger.

## Préparer une partie

Le bouton **?** du menu donne accès aux commandes et au tutoriel interactif. Celui-ci utilise une partie d'entraînement séparée. Revenir au menu restaure les réglages précédents.

- Cliquer sur un portrait pour choisir une couleur, un accessoire, une humeur et les noms des blobs. Les quatre accessoires principaux sont dessinés en jeu. Seize autres viennent de la planche en pâte à modeler `assets/hats.png`.
- **Favoris et codes** permet de conserver un terrain, d’en partager le code ou de retrouver les dix dernières parties terminées. Le code reproduit le paysage et le relief initial. Les positions des équipes sont tirées à chaque partie.
- La roue dentée ouvre les réglages de vitesse de l’IA, de transitions, de taille de l’interface, de couleurs, de météo et de pause automatique. Elle permet aussi de réattribuer les touches principales et de passer en plein écran.
- Le navigateur conserve une partie en cours si le stockage local IndexedDB est disponible. La sauvegarde se fait au changement de tour, en pause et régulièrement en jeu. Attendre la confirmation dans le menu Pause avant de fermer la page. Pendant un effondrement, la reprise utilise le dernier terrain stable enregistré. **Quitter** abandonne la partie et efface sa sauvegarde. Le tutoriel garde la sauvegarde intacte.
- Le menu **Préréglages** remplit les réglages d'un coup, modifiables ensuite à volonté. **Partie rapide** lance un duel à trois blobs par équipe, **Classique** un duel à quatre, **Grande bataille** quatre équipes de cinq. **Chaos** accélère la montée des eaux et augmente le nombre de mines. **Entraînement** donne le contrôle des deux équipes aux joueurs locaux, sans limite de temps.
- Les flèches parcourent les paysages et les cartes. Cliquer sur leur nom ouvre la grille complète. L'aperçu montre le terrain généré pour la prochaine partie. Changer uniquement le paysage conserve le relief. Le dé permet de relancer la génération.
- Les préférences sont enregistrées localement si le navigateur le permet. Les sons sont synthétisés avec Web Audio après une première interaction. La musique du menu, les voix, les effets et l'ambiance se règlent séparément.
- Le menu tient en trois panneaux : **Équipes**, **Partie** (règle, manches et options avancées) et le terrain avec le bouton **Jouer**. Sur un écran moins large, le panneau Partie passe sous les deux autres. Le menu, l'écran de fin et la pause se réduisent légèrement plutôt que de déborder de l'écran. Sur un téléphone tenu droit, le menu garde sa taille et défile, sans barre de défilement.
- Survoler une règle, un nombre de manches, un arsenal ou une option avancée affiche son explication dans une info-bulle. Sur écran tactile, l'info-bulle apparaît quelques secondes après un appui.

## Règles

Une partie se joue sous une règle, choisie dans le menu :

- **Classique** : la dernière équipe debout gagne.
- **Colline** (roi de la colline) : une zone marquée d'un drapeau apparaît sur la carte. À la fin de chaque tour, l'équipe seule dans la zone marque 1 point. Personne ne marque si plusieurs équipes s'y trouvent. La première à 10 points gagne, ou la dernière équipe debout. La colline change de place tous les quatre tours par équipe, ou quand la mer l'atteint. Les points s'affichent dans la barre des équipes (⚑).
- **Roi** (protège ton roi) : le premier blob de chaque équipe porte une couronne et 150 PV. Il marche, saute, se téléporte et pose des poutres, mais ne se bat qu'une fois seul de son équipe. Une équipe qui perd son roi abandonne : ses autres blobs quittent le terrain.
- **Loterie** : à chaque tour, une seule arme tirée au sort, plus « Passer son tour ». Les caisses ne contiennent que des soins.
- **Arsenal** (arsenal limité) : une seule famille d'armes, au choix **Grenades** (grenade, grenade à fragments, dynamite), **Corps à corps** (fusil à pompe, batte, mitraillette) ou **Roquettes** (bazooka, missile guidé, frappe aérienne). Le téléporteur, la poutre et « Passer son tour » restent disponibles. Les caisses ne donnent que ces armes et ces outils.
- **Fragiles** : tous les blobs ont 1 PV. La moindre touche ou une chute trop haute est fatale. Pas de trousse de soin.
- **Surprise** : une règle (hors Classique) et un arsenal tirés au sort à chaque partie, ou à chaque manche d'une ligue.

L'IA connaît ces règles : elle vise en priorité les rois et les blobs installés sur la colline, protège son roi, se téléporte vers la colline et, au corps à corps, va chercher l'adversaire.

## Ligue

**Manches** propose une partie unique ou une ligue en 3, 5 ou 7 manches. Les équipes et les réglages restent ceux du lancement de la ligue. Chaque manche se joue sur un nouveau relief, choisi selon le paysage et la carte du menu (la première manche utilise le terrain affiché).

À la fin de chaque manche, l'équipe gagnante marque 3 points et chaque blob encore debout rapporte 1 point à son équipe. Un match nul ne rapporte rien. Le classement cumulé s'affiche à la fin de chaque manche et dans le classement en cours de partie (☷). À égalité de points, la somme des PV restants à la fin de chaque manche départage les équipes.

La ligue est conservée sur l'appareil. Une manche interrompue se reprend avec **Reprendre la partie**. Entre deux manches, le menu propose **Continuer la ligue**. Lancer une nouvelle partie ou une nouvelle ligue abandonne la ligue en cours, après confirmation.

## Partie

- 2 à 4 équipes de 2 à 6 blobs, chacune jouée par un humain (sur le même écran) ou par l'ordinateur (débutant ou coriace).
- Quinze paysages au choix ou tirés au hasard. Prairie, Désert, Banquise et Volcan sont rejoints par Jungle, Mars, Forêt magique, Pâtisserie, Île pirate, Halloween, Royaume, Fonds marins, Préhistoire, Chambre et Céleste. Les variations de météo sont visuelles. Le vent conserve son effet habituel.
- Dans **Options avancées**, deux règles indépendantes sont désactivées par défaut.
  - **Physique du paysage** ajoute la glisse sur la banquise, la pesanteur réduite sur Mars, le sable friable du désert, les lianes de la jungle (sauter à proximité puis sauter pour lâcher), le glaçage rebondissant et le caramel collant en pâtisserie, la flottabilité et les courants sous la mer, les courants ascendants dans le ciel et les pavés mobiles sur les plateformes fines de la chambre. Les autres paysages gardent la physique classique.
  - **Effondrements** fait tomber verticalement les fragments privés de leur support. Les îles déjà suspendues possèdent un point d’ancrage à la création de la carte.
- Le terrain change à chaque partie : collines, grottes, îles flottantes, arbres. Chaque explosion le creuse.
- Les 23 cartes et les 15 paysages donnent 345 combinaisons avant variation du relief. Le menu montre un aperçu de chacune. Les douze nouvelles cartes sont Donut, Escaliers, Château, Volcan, Champignons, Serpent, Squelette, Spirale, Nuages, Sablier, Ruines et Falaise. Les onze cartes d’origine restent disponibles.
  - **Île unique** : la carte classique, collines, grottes et îles flottantes.
  - **Deux îles** : deux camps séparés par un bras de mer.
  - **Archipel** : quatre ou cinq îlots escarpés.
  - **Vallée** : deux hauteurs dominant un fond de vallée.
  - **Montagne** : un grand pic au centre, souvent percé d'un tunnel.
  - **Plateformes** : trois étages de dalles suspendues au-dessus d'une plaine.
  - **Pitons** : de hautes colonnes de roche sur une plaine.
  - **Caverne** : un plafond hérissé de stalactites. Les caisses tombent sous la voûte. En entraînement uniquement, l'avion et la météorite passent sous la voûte.
  - **Labyrinthe** : un bloc creusé de galeries et de puits.
  - **Gruyère** : un bloc criblé de trous ronds.
  - **Îles et pont** : deux falaises reliées par un pont de planches.
- Sur les cartes à galeries ou à étages (Plateformes, Caverne, Labyrinthe, Gruyère), les blobs peuvent démarrer à n'importe quel étage, pas seulement en surface.
- Un tour dure 30 à 90 s ou peut être illimité. Le vent change à chaque tour.
- Un blob blessé pendant son tour le termine. Une chute trop haute blesse, un blob qui tombe à l'eau est perdu.
- La mer peut monter après dix tours par équipe, ou quatre en mode Chaos.
- L'écran de fin affiche le temps de jeu, les survivants et les récompenses. **Revanche** restaure le terrain initial et redistribue les personnages, sous la même règle. **Changer de carte** ouvre la galerie. En ligue, **Manche suivante** remplace ces deux boutons.

## Armes

Bazooka (dévié par le vent), missile guidé, grenade (mèche de 1 à 5 s), grenade à fragments, fusil à pompe (deux coups), mitraillette, batte, dynamite, mine, frappe aérienne, téléporteur, poutre, passer son tour.

Le préréglage **Entraînement** lance une partie unique sous la règle Classique. Les deux équipes disposent de toutes les armes standard, des équipements et des douze armes spéciales en quantité illimitée dès le premier tour. Ouvrir les actions avec **Tab** ou un clic droit. Le symbole **∞** indique un stock illimité. Choisir un autre préréglage, une autre règle ou une ligue rétablit les stocks habituels, même avec un temps de tour illimité.

### Armes spéciales des caisses

En Classique, Colline et Roi, chaque largage donne 30 % de chances de recevoir 30 PV, 45 % de trouver un équipement standard et 25 % de trouver une arme spéciale. En Fragiles, les équipements standard remplacent les soins. Loterie et Arsenal conservent leurs restrictions. Les caisses d'armes ont toutes le même aspect. Une étoile dorée signale une arme spéciale au ramassage. Chaque exemplaire ajoute une utilisation au stock de l'équipe. L'onglet **Spéciales** apparaît quand l'équipe en possède au moins une.

| Arme de destruction | Utilisation |
|---|---|
| Banane explosive | Régler la mèche avec 1 à 5, puis lancer comme une grenade. Cinq mini-bananes rebondissent et explosent en cascade. |
| Météorite | Cliquer pour faire tomber un rocher sur le premier obstacle à la verticale de la cible. |
| Mouton kamikaze | Appuyer sur Feu pour le lâcher dans la direction du blob. Il saute les obstacles. Appuyer à nouveau pour le faire exploser, sinon il explose après six secondes. |
| Sainte Grenade | Régler la mèche et lancer. Un chœur annonce la détonation de grande portée. |
| Éruption volcanique | Cliquer près du sol pour faire jaillir une salve de roches incandescentes. |
| Trou noir | Cliquer pour attirer les blobs, les mines et les barils avant l'implosion. |

| Arme décalée | Utilisation |
|---|---|
| Vache folle | Appuyer sur Feu pour la faire charger devant soi. Elle projette les blobs qu'elle percute. |
| Gant de boxe géant | Viser un voisin et appuyer sur Feu. Le coup inflige peu de dégâts directs mais projette très loin. |
| Ruche | Régler la mèche et lancer. Les abeilles poursuivent les blobs proches, y compris les alliés. |
| Aimant géant | Cliquer pour attirer les mines et les barils. Ceux qui arrivent au contact s'amorcent. |
| Canard explosif | Doser le lancer pour atteindre l'eau. Le canard nage puis bondit sur une cible proche. Sur la terre ferme, il explose au premier impact. |
| Tornade | Cliquer pour la faire apparaître. Elle s'éloigne du tireur en emportant les blobs puis les relâche. |

## Commandes

| Touche | Action |
|---|---|
| ← → | Marcher |
| Maj maintenue ou bouton ☷ | Consulter le classement, les PV et les statistiques en suspendant la partie |
| Espace pendant le tour de l’IA | Maintenir pour accélérer temporairement à ×4 |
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

Le panneau des actions propose des catégories et trois raccourcis. Le bouton étoilé permet de placer une action en tête. Dans le panneau, naviguer avec les flèches, valider avec Entrée et fermer avec Échap. À la manette standard, Y ouvre le panneau, la croix directionnelle déplace la sélection, A valide et B ferme. La manette ne remplace pas toutes les commandes du jeu.

La mini-carte suit les modifications du terrain. Cliquer dessus pour déplacer la vue. Les deux autres boutons affichent la carte entière et recentrent sur le blob actif. Le double-clic sur un blob recentre aussi la caméra hors des modes de ciblage.

Sur téléphone et tablette, les commandes tactiles sont regroupées par pouce. Dans Pause, régler leur taille, leur opacité, leur disposition et les vibrations. Le plein écran et les vibrations dépendent du navigateur.

La caméra suit les projectiles en vol et ne se recentre sur un blob qu'au changement de joueur. Pour une frappe aérienne, elle suit l'avion jusqu'au largage, puis les bombes, et reste sur les dégâts.

Au fusil à pompe, les dégâts du premier coup sont décomptés avant le second : un blob tombé à 0 meurt aussitôt.

## Images

La planche `assets/specials-sheet.png` contient les douze armes exclusives aux caisses. Les mêmes figurines en pâte à modeler servent dans le panneau et sur le terrain. Le jeu anime les effets autour d'elles et dessine les abeilles et les roches de lave.

La planche `assets/interface.png` fournit les quatre portraits, les objets, le trophée et les icônes de l'interface. Les visages et les accessoires sont dessinés à part pendant la partie.

Les paysages utilisent les panoramas de `assets/world-0.png` et `assets/world-1.png`. Les planches `world-2.png` à `world-4.png` contiennent chacune cinq lignes de cinq objets. Chaque ligne correspond à un paysage dans l'ordre de `WORLDS` dans `tools/sprites.py`. Les trois premiers objets sont des obstacles destructibles. Les deux autres sont des ornements sans collision. La planche `world-5.png` ajoute deux grands décors plus rares et deux petits accessoires pour chacun des quatre paysages d'origine.

Les grands décors sont tirés sans répétition jusqu'à épuisement des modèles disponibles. La place libre sur la carte détermine combien peuvent apparaître. Les petits décors poussent en groupes. La neige, les strates de sable, les fissures du basalte et les autres motifs sont dessinés lors de la génération du terrain. Les particules d'ambiance passent derrière les personnages.

Les décors d'origine (arbre, cactus, sapin, arbre mort), une partie des objets (caisse, trousse de soin, tombe, baril, parachute, poutre), le corps des blobs, l'avion de la frappe aérienne, les bouffées de fumée, les armes, leurs projectiles (éclats de la grenade à fragments compris), le portail du téléporteur et le sablier de « Passer son tour » viennent de planches d'images rangées dans `assets/`. Les icônes du panneau des armes utilisent les mêmes images, et le portail marque aussi la destination du téléporteur. Restent dessinés par le code : la flamme des roquettes, l'étincelle de la mèche, le clignotement des mines, les étincelles, l'onde de choc des explosions et les bulles.

La planche des armes (`assets/weapons-sheet.png`) a été obtenue de ChatGPT en présentant les armes comme des jouets en pâte à modeler de dessin animé. Le pistolet à bouchon tient lieu de fusil à pompe, le pistolet jouet de mitraillette.

Le relief du terrain vient d'une texture de pâte grise raccordable (`assets/clay-texture.png`). Le script en fait un carreau de 256 px en niveaux de gris, centré sur 128 avec un contraste fixé, et le jeu module la luminosité de chaque pixel du terrain avec ce carreau répété. Les couleurs de chaque paysage restent calculées par le code. La mer ou la lave reçoit aussi cette texture, étirée à l'horizontale et dérivant avec les vagues.

Le jeu recolore les blobs selon leur équipe, les miettes selon les couches du terrain et les éclaboussures selon la couleur de l'eau. Le visage des blobs (yeux, humeurs, clignement) reste dessiné par le code.

Après avoir modifié ou ajouté une planche, lancer `python tools/sprites.py` (il faut Pillow et numpy). Le script découpe chaque planche selon sa grille (ou autour de chaque objet quand les objets débordent de la grille, comme sur la planche des armes), réduit les images, les encode en WebP et les inscrit dans `index.html`, entre les marqueurs `sprites:begin` et `sprites:end`. Les planches et leur grille sont déclarées en tête du script.

Les images sont intégrées dans la page plutôt que chargées depuis `assets/`. Le jeu reste ainsi un seul fichier qui s'ouvre directement depuis le disque, et le terrain peut relire les pixels des décors pour calculer les collisions, ce que le navigateur interdit pour une image chargée depuis un fichier local.

## Polices et icônes

Les polices Lilita One et Nunito (licence SIL Open Font License 1.1) sont rangées dans `assets/fonts/` avec leur licence. Il s'agit du sous-ensemble latin servi par Google Fonts. Nunito est une police variable : un seul fichier couvre toutes les graisses. Les autres caractères, comme les flèches et les symboles, utilisent les polices du système.

Les icônes de l'application, dans `icons/`, reprennent le premier portrait de `assets/interface.png` sur le bois des menus. L'icône « maskable » garde le blob dans la zone qu'Android ne découpe pas.

Après avoir changé une police ou le portrait, lancer `python tools/pwa.py` (il faut Pillow). Le script refait les icônes et inscrit les polices dans `index.html`, entre les marqueurs `fonts:begin` et `fonts:end`.

## Vérifier les armes spéciales

Avec Node.js, Playwright et Chromium installés, lancer `node tools/test-specials.cjs`. La variable `BROWSER_CHANNEL=chrome` permet d'utiliser Chrome installé sur la machine. Le test vérifie les caisses, le panneau des actions, les effets des douze armes, les changements de tour et les tirs de l'IA dans une copie isolée du jeu.

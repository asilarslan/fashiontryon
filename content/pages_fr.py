# Pages de contenu françaises de fashiontryon.app (voir PAGES_SPEC.md).
# Public visé : France, Belgique, Suisse, Québec. App en anglais : les libellés de l'interface restent en anglais.

PAGES = [
dict(key="dresses", kind="k1", lang="fr", path="/fr/essayer/robes/",
     title="Essayer une robe en ligne : essayage virtuel sur votre photo",
     desc="Comment essayer virtuellement une robe avant de l’acheter : choisir la bonne photo, juger longueur, coupe et couleur, et ce que l’essayage ne dit pas.",
     h1="Essayer une robe virtuellement avant de l’acheter",
     intro="Une robe se juge d’un coup d’œil, mais seulement une fois portée : la longueur, l’encolure et la couleur changent tout. L’essayage virtuel vous donne ce premier coup d’œil sans passer par la cabine.",
     img="ex1-result",
     body="""<h2>Pourquoi la robe est la pièce la plus difficile à acheter en ligne</h2>
<p>Sur une photo produit, une robe est portée par un mannequin d’une certaine taille, dans une pose étudiée, sous une lumière de studio. Chez vous, la même robe peut tomber à mi-mollet au lieu du genou, l’imprimé peut paraître plus chargé et le rouge plus vif. Comme une robe forme une silhouette entière, il n’y a pas de pièce à côté pour « rattraper » ce qui ne va pas.</p>
<p>Voir la robe sur votre propre corps permet de trancher plus vite sur trois points : la coupe vous met-elle en valeur, la couleur s’accorde-t-elle à votre teint, et la longueur convient-elle à l’usage prévu (bureau, mariage, été en ville).</p>
<h2>Essayer une robe en trois étapes</h2>
<ol>
<li><b>Votre photo :</b> en pied, debout, de face, dans une tenue près du corps. Une robe longue a besoin de voir vos chevilles pour être placée correctement.</li>
<li><b>La photo de la robe :</b> enregistrez l’image principale de la fiche produit, celle qui montre la robe entière de face. Dans Fashion Try On, importez-la avec « Upload » à l’étape 2, ou parcourez la catégorie Dresses de la collection intégrée.</li>
<li><b>Le résultat :</b> touchez Try On Outfit, puis comparez avec « Try Another Outfit » si vous hésitez entre deux modèles ou deux coloris.</li>
</ol>
<h2>Ce qu’il faut regarder sur le résultat</h2>
<ol class="checks">
<li><b>La longueur</b> par rapport à vos genoux et vos chevilles. Une midi qui coupe le mollet au point le plus large n’a pas le même effet qu’une midi juste sous le genou.</li>
<li><b>L’encolure</b> : col V, col rond, col carré ou bustier changent la proportion entre le buste et le visage.</li>
<li><b>La taille</b> : marquée, empire, basse ou absente. C’est souvent ce point qui décide si la robe vous « va » ou non.</li>
<li><b>La couleur près du visage</b> : un rouge franc, un pastel ou un imprimé fleuri ne réagissent pas pareil selon le teint et la couleur des cheveux.</li>
<li><b>L’imprimé</b> : la taille des motifs par rapport à votre gabarit. De grandes fleurs peuvent écraser une petite silhouette.</li>
</ol>
<h2>Les types de robes qui se prêtent bien à l’essayage</h2>
<p>Les robes d’été fluides, les robes chemises, les robes portefeuille et les robes droites donnent des aperçus faciles à lire, car leur forme est nette sur la photo produit. Les robes à volants superposés, comme la robe rouge de notre exemple, montrent bien le volume et le mouvement. Les robes très structurées ou à découpes complexes demandent une photo produit de bonne qualité, prise de face.</p>
<h3>Et la taille ?</h3>
<p>L’essayage virtuel montre le style, la couleur et l’allure générale, pas l’ajustement d’une taille donnée. Pour la taille, prenez vos mesures (poitrine, taille, hanches) et comparez-les avec le guide de la marque. Si vous achetez sur un site étranger, notre convertisseur de tailles aide à passer d’un 40 français à un UK 12 ou un US 8.</p>
<h2>Petites astuces avant de commander</h2>
<ul>
<li>Lisez la composition : un viscose fluide tombe autrement qu’un coton épais, même à coupe identique.</li>
<li>Cherchez la longueur en centimètres dans la fiche produit et comparez avec une robe que vous possédez.</li>
<li>Enregistrez le résultat dans Photos et montrez-le à une amie avant de valider le panier.</li>
</ul>""",
     faq=[("Peut-on essayer une robe en ligne sur sa propre photo ?", "Oui. Avec une app d’essayage virtuel, vous importez une photo de vous en pied et la photo de la robe ; l’IA génère une image de vous la portant."),
          ("L’essayage virtuel montre-t-il si la robe sera à ma taille ?", "Non. Il montre la coupe, la longueur approximative et la couleur sur vous. Pour la taille, utilisez vos mensurations et le guide de la marque."),
          ("Quelle photo de robe donne le meilleur résultat ?", "La photo principale de la fiche produit, robe entière de face, sur fond uni ou portée par un mannequin, sans texte ni montage."),
          ("Comment choisir la longueur d’une robe ?", "Regardez où l’ourlet tombe par rapport au genou et au mollet sur le résultat, et vérifiez la longueur en centimètres indiquée par le vendeur.")],
     related=["dress-silhouettes", "wedding-guest", "skirts"]),

dict(key="shirts-blouses", kind="k1", lang="fr", path="/fr/essayer/chemises-chemisiers/",
     title="Essayer chemises et chemisiers en ligne : essayage virtuel",
     desc="Chemise blanche, chemisier en satin ou blouse fleurie : comment les essayer virtuellement sur votre photo et juger col, manches, matière et couleur.",
     h1="Essayer une chemise ou un chemisier sur votre photo",
     intro="Une chemise paraît simple, mais le col, la longueur des manches et la brillance du tissu changent complètement l’effet. L’essayage virtuel vous montre ces détails sur vous avant l’achat.",
     img="ex2-result",
     body="""<h2>Chemise, chemisier, blouse : de quoi parle-t-on ?</h2>
<p>En français, la <b>chemise</b> désigne la pièce boutonnée à col, pour homme comme pour femme. Le <b>chemisier</b> est sa version féminine, souvent plus fluide. La <b>blouse</b> est plus libre encore : imprimés, manches bouffantes, encolures nouées. Les trois se portent près du visage, ce qui rend la couleur et le col particulièrement visibles.</p>
<p>La collection intégrée de Fashion Try On propose justement plusieurs exemples dans la catégorie Shirts : White Silk Blouse, Pink Satin Shirt, Floral Print Blouse, Striped Button-Up, Black Formal Shirt ou Checkered Shirt. Vous pouvez aussi importer la photo de n’importe quelle chemise repérée en boutique en ligne.</p>
<h2>Comment obtenir un essayage réaliste</h2>
<ol>
<li>Prenez une photo en pied ou au moins jusqu’aux cuisses, debout, de face, les bras légèrement écartés pour que les manches puissent être placées.</li>
<li>Portez un haut ajusté sur la photo : un pull épais ou une veste masquent vos épaules.</li>
<li>Choisissez une photo produit où la chemise est vue de face, boutonnée, sans veste par-dessus.</li>
</ol>
<h2>Les points à vérifier sur le résultat</h2>
<ol class="checks">
<li><b>Le col</b> : col classique, col Claudine, col lavallière ou col mao. Il encadre le visage et change l’allure de tout le haut du corps.</li>
<li><b>La ligne d’épaule</b> : une couture tombante donne un effet décontracté, une couture à l’épaule un effet plus net et professionnel.</li>
<li><b>La longueur</b> : à porter dedans ou dehors ? Une chemise courte et droite se porte sur le pantalon, une chemise longue se rentre ou se noue.</li>
<li><b>La matière</b> : le satin et la soie accrochent la lumière, le coton popeline reste mat. Sur le résultat, regardez si la brillance vous plaît.</li>
<li><b>Les motifs</b> : rayures, carreaux et fleurs. Des rayures fines allongent, de gros carreaux élargissent.</li>
</ol>
<h2>Quelle chemise pour quel usage ?</h2>
<div class="table-scroll"><table>
<tr><th>Modèle</th><th>Usage typique</th><th>À vérifier à l’essayage</th></tr>
<tr><td>Chemisier blanc en soie</td><td>Bureau, entretien, dîner</td><td>Transparence suggérée, tombé</td></tr>
<tr><td>Chemise en satin rose</td><td>Soirée, rendez-vous</td><td>Brillance, nuance près du visage</td></tr>
<tr><td>Blouse à imprimé fleuri</td><td>Week-end, été, brunch</td><td>Taille des motifs, volume des manches</td></tr>
<tr><td>Chemise rayée boutonnée</td><td>Business casual</td><td>Sens et largeur des rayures</td></tr>
<tr><td>Chemise noire habillée</td><td>Soirée, cérémonie</td><td>Contraste avec le teint</td></tr>
<tr><td>Chemise à carreaux</td><td>Décontracté, mi-saison</td><td>Taille des carreaux, effet de volume</td></tr>
</table></div>
<h3>Le cas de la chemise blanche</h3>
<p>Il existe des dizaines de blancs : blanc optique, écru, ivoire, crème. Sur une photo produit très éclairée, ils se ressemblent tous. Essayez deux versions côte à côte avec « Try Another Outfit » et comparez près du visage : c’est souvent là que l’on voit lequel vous éclaire.</p>
<h2>Et la taille ?</h2>
<p>L’essayage montre le style, pas l’ajustement. Pour une chemise homme, la taille dépend surtout de l’encolure (en centimètres en Europe) ; pour un chemisier femme, du tour de poitrine. Notez vos mesures et comparez-les au guide du vendeur.</p>
<h3>Chemise rentrée ou portée dehors</h3>
<p>Sur la photo produit, la chemise est souvent rentrée dans un pantalon ou une jupe. Si vous comptez la porter dehors, cherchez une photo où elle l’est aussi, ou partez d’une photo de vous en jean : le résultat sera plus proche de votre usage réel.</p>""",
     faq=[("Comment essayer une chemise en ligne avant de l’acheter ?", "Importez une photo de vous de face, puis la photo produit de la chemise dans une app d’essayage virtuel. Vous voyez le col, la couleur et la longueur sur vous."),
          ("Quelle est la différence entre une chemise et un chemisier ?", "La chemise est la pièce boutonnée à col, unisexe ; le chemisier est sa version féminine, souvent plus fluide et plus légère."),
          ("Comment savoir si une couleur de chemise me va ?", "Regardez le résultat près du visage : une couleur qui vous va éclaire le teint, une couleur qui ne vous va pas creuse les traits ou fait ressortir les cernes.")],
     related=["tops-tshirts", "business-casual", "job-interview"]),

dict(key="jackets-coats", kind="k1", lang="fr", path="/fr/essayer/vestes-manteaux/",
     title="Essayer vestes et manteaux en ligne : essayage virtuel",
     desc="Trench, manteau long, veste courte ou blouson : comment essayer virtuellement une veste ou un manteau sur votre photo et juger longueur, volume et couleur.",
     h1="Essayer une veste ou un manteau avant de l’acheter",
     intro="Un manteau se porte tous les jours pendant des mois, et c’est souvent l’achat le plus cher de la saison. Voir la longueur et le volume sur votre silhouette évite les regrets.",
     img="screen-3",
     body="""<h2>Ce qui change tout sur une veste ou un manteau</h2>
<p>Deux manteaux camel peuvent n’avoir rien en commun une fois portés. L’un s’arrête aux hanches et donne une allure sportive, l’autre descend au mollet et allonge la silhouette. Les épaules tombantes d’un modèle oversize ne font pas le même effet qu’une coupe cintrée. Sur la photo produit, ces différences sont difficiles à lire, surtout quand le mannequin est photographié de trois quarts.</p>
<h2>Comment essayer une veste virtuellement</h2>
<ol>
<li><b>Photo de vous</b> : en pied, de face, dans des vêtements fins. Si vous portez déjà un gros manteau sur la photo, l’IA a moins d’informations sur vos épaules et votre taille.</li>
<li><b>Photo de la veste</b> : de face, ouverte ou fermée selon la façon dont vous comptez la porter. Dans Fashion Try On, parcourez la catégorie Jackets ou importez l’image de la boutique à l’étape 2.</li>
<li><b>Comparaison</b> : essayez la même coupe en deux longueurs ou deux couleurs, puis consultez vos essais dans « View History ».</li>
</ol>
<h2>Les points à juger sur le résultat</h2>
<ol class="checks">
<li><b>La longueur</b> : hanche, mi-cuisse, genou ou mollet. Plus le manteau est long, plus la question des proportions avec vos jambes compte.</li>
<li><b>Les épaules</b> : structurées, naturelles ou tombantes. Elles décident si la veste paraît habillée ou décontractée.</li>
<li><b>Le volume</b> : une coupe ample donne du style mais peut écraser une petite silhouette ; une coupe ajustée marque la taille.</li>
<li><b>Le col</b> : col tailleur, col montant, capuche, revers larges. Il structure le haut du corps.</li>
<li><b>La couleur</b> : un manteau se voit avant tout le reste en hiver. Vérifiez qu’il s’accorde avec vos tenues habituelles.</li>
</ol>
<h2>Repères par type de veste</h2>
<div class="table-scroll"><table>
<tr><th>Pièce</th><th>Longueur courante</th><th>Points d’attention</th></tr>
<tr><td>Trench</td><td>Genou ou mi-mollet</td><td>Ceinture nouée ou ouverte, largeur des revers</td></tr>
<tr><td>Manteau en laine</td><td>Genou à cheville</td><td>Épaules, droiture du tombé</td></tr>
<tr><td>Veste courte / perfecto</td><td>Taille ou hanche</td><td>Proportion avec le bas</td></tr>
<tr><td>Doudoune</td><td>Hanche à mi-cuisse</td><td>Volume des matelassages</td></tr>
<tr><td>Veste en jean</td><td>Taille ou hanche</td><td>Délavage, coupe ample ou ajustée</td></tr>
</table></div>
<h3>Pensez à ce que vous porterez dessous</h3>
<p>Une veste qui tombe parfaitement sur un t-shirt peut serrer sur un pull épais. L’essayage virtuel montre l’allure, pas l’aisance réelle. Pour un manteau d’hiver, la fiche produit indique souvent s’il est prévu pour être porté sur une maille ; à défaut, regardez le tour de poitrine du vêtement à plat et comparez avec une veste que vous aimez.</p>
<h2>Avant de commander</h2>
<ul>
<li>Vérifiez la composition : une part de laine importante tient mieux chaud et garde sa forme plus longtemps.</li>
<li>Regardez la longueur dos en centimètres et comparez avec un manteau que vous possédez.</li>
<li>Pour les tailles internationales, notre convertisseur donne les équivalences FR, EU, UK et US.</li>
</ul>
<h3>Une couleur qui va avec tout</h3>
<p>Un manteau se porte sur presque toutes vos tenues d’hiver. Avant de choisir un vert, un rouge ou un camel, regardez vos pantalons et vos chaussures les plus portés : la nouvelle couleur doit s’y accorder. Un essai sur une photo où vous portez votre tenue habituelle aide à en juger.</p>""",
     faq=[("Peut-on essayer un manteau virtuellement ?", "Oui. Importez une photo de vous en pied et la photo produit du manteau, vu de face. L’essayage montre la longueur, le volume et la couleur sur votre silhouette."),
          ("Quelle longueur de manteau choisir quand on est petite ?", "Une longueur au genou ou juste au-dessus, une coupe droite et un col pas trop volumineux allongent généralement la silhouette. L’essayage sur votre photo aide à comparer."),
          ("L’essayage virtuel indique-t-il si je peux porter un pull dessous ?", "Non. Il montre l’allure générale, pas l’aisance. Comparez les mesures à plat du vêtement avec une veste que vous portez déjà sur une maille.")],
     related=["suits-blazers", "knitwear", "city-vacation"]),

dict(key="pants-jeans", kind="k1", lang="fr", path="/fr/essayer/pantalons-jeans/",
     title="Essayer pantalons et jeans en ligne : essayage virtuel",
     desc="Jean droit, flare, large ou slim, pantalon à pinces : comment les essayer virtuellement sur votre photo et juger coupe, longueur et hauteur de taille.",
     h1="Essayer un pantalon ou un jean sur votre photo",
     intro="Avec un pantalon, tout se joue à la coupe : hauteur de taille, largeur de jambe et longueur. L’essayage virtuel vous aide à voir quelle forme équilibre votre silhouette.",
     img="screen-3",
     body="""<h2>Pourquoi on renvoie si souvent les jeans</h2>
<p>Le jean est l’un des vêtements les plus difficiles à acheter à distance. Deux modèles en même taille peuvent avoir une hauteur de taille, une largeur de cuisse et un ourlet complètement différents. Et l’effet sur la silhouette dépend autant de la coupe que du haut avec lequel on le porte. L’essayage virtuel ne règle pas la question de la taille, mais il vous montre si la forme vous plaît sur vous.</p>
<h2>Comment essayer un pantalon virtuellement</h2>
<ol>
<li><b>Une photo vraiment en pied</b> : chaussures comprises. Sans les chevilles, impossible de juger la longueur.</li>
<li><b>Une tenue près du corps</b> sur la photo, par exemple un legging ou un jean slim, pour que la forme de vos jambes soit lisible.</li>
<li><b>La photo produit de face</b>, pantalon entier, porté ou à plat. Dans Fashion Try On, importez-la à l’étape 2 ou parcourez la catégorie Pants.</li>
</ol>
<h2>Les coupes, et ce qu’elles changent</h2>
<div class="table-scroll"><table>
<tr><th>Coupe</th><th>Effet général</th><th>À vérifier sur l’essayage</th></tr>
<tr><td>Slim / skinny</td><td>Suit la jambe, met le haut en avant</td><td>Équilibre avec un haut ample</td></tr>
<tr><td>Droit</td><td>Classique, polyvalent</td><td>Longueur de l’ourlet sur la chaussure</td></tr>
<tr><td>Flare / bootcut</td><td>Allonge la jambe, rétro</td><td>Évasement par rapport aux hanches</td></tr>
<tr><td>Large / wide leg</td><td>Fluide, élégant ou décontracté</td><td>Proportion buste-jambes</td></tr>
<tr><td>Mom / baggy</td><td>Décontracté, volume aux hanches</td><td>Hauteur de taille, volume cuisse</td></tr>
<tr><td>Pantalon à pinces</td><td>Habillé, tailleur</td><td>Tombé du pli, longueur</td></tr>
</table></div>
<h2>Les points de contrôle</h2>
<ol class="checks">
<li><b>La hauteur de taille</b> : taille haute, normale ou basse. Elle déplace visuellement la limite entre buste et jambes.</li>
<li><b>La largeur au genou et à l’ourlet</b> : c’est elle qui définit la coupe, plus que la cuisse.</li>
<li><b>La longueur</b> : ourlet sur la chaussure, cheville dégagée (7/8) ou au sol. Prévoyez les chaussures que vous porterez.</li>
<li><b>La couleur et le délavage</b> : un brut foncé paraît plus habillé, un délavage clair plus décontracté.</li>
</ol>
<h3>Le haut compte aussi</h3>
<p>Un pantalon large avec un haut ample peut effacer la silhouette, alors qu’un haut court ou rentré la redessine. Après l’essai du pantalon, essayez le haut que vous comptez porter avec, ou faites l’inverse : partez d’une photo où vous portez déjà le haut.</p>
<h2>Pour la taille, mesurez</h2>
<p>Les tailles de jean s’expriment souvent en pouces (W pour le tour de taille, L pour la longueur d’entrejambe), surtout chez les marques américaines. Mesurez votre tour de taille et votre entrejambe, puis comparez au guide de la marque. Notre convertisseur aide à traduire un 38 français en tour de taille en pouces.</p>
<h3>Brut, noir, clair ou coloré</h3>
<p>La couleur d’un jean change son registre autant que sa coupe. Un brut foncé passe du bureau décontracté au dîner, un noir s’habille facilement, un délavage clair reste estival et détendu. Comparez deux teintes du même modèle sur votre photo avant de choisir.</p>""",
     faq=[("Comment savoir quelle coupe de jean me va sans l’essayer ?", "Essayez virtuellement plusieurs coupes (droite, flare, large) sur la même photo en pied et comparez l’équilibre de la silhouette. Pour la taille, fiez-vous à vos mesures."),
          ("Que signifient W et L sur un jean ?", "W (waist) est le tour de taille en pouces, L (length) la longueur d’entrejambe en pouces. Un W28 correspond environ à un 36-38 français selon les marques."),
          ("Faut-il une photo avec chaussures pour essayer un pantalon ?", "Oui, c’est préférable. Les pieds et les chevilles doivent être visibles pour que la longueur du pantalon soit crédible sur le résultat.")],
     related=["tops-tshirts", "weekend-casual", "how-to-measure-yourself"]),

dict(key="skirts", kind="k1", lang="fr", path="/fr/essayer/jupes/",
     title="Essayer une jupe en ligne : essayage virtuel sur votre photo",
     desc="Jupe midi, plissée, crayon, portefeuille ou mini : comment essayer une jupe virtuellement sur votre photo et choisir la bonne longueur et le bon volume.",
     h1="Essayer une jupe virtuellement avant de l’acheter",
     intro="Une jupe se choisit surtout pour sa longueur et son volume, deux choses que la photo produit montre mal. Sur votre propre photo, la différence entre une midi et une maxi saute aux yeux.",
     img="ex1-result",
     body="""<h2>Longueur et volume : les deux questions d’une jupe</h2>
<p>Une même jupe plissée peut paraître élégante sur une personne et alourdir la silhouette d’une autre, simplement parce que l’ourlet tombe à un endroit différent de la jambe. Le volume compte tout autant : une jupe trapèze s’évase dès les hanches, une jupe crayon les suit, une jupe à volants ajoute du mouvement vers le bas.</p>
<h2>Les principales formes de jupes</h2>
<div class="table-scroll"><table>
<tr><th>Forme</th><th>Silhouette</th><th>À regarder sur l’essayage</th></tr>
<tr><td>Crayon</td><td>Près du corps, jusqu’au genou</td><td>Ligne des hanches, longueur</td></tr>
<tr><td>Trapèze (A-line)</td><td>S’évase doucement depuis la taille</td><td>Ampleur de l’ourlet</td></tr>
<tr><td>Plissée</td><td>Mouvement, souvent midi</td><td>Volume des plis aux hanches</td></tr>
<tr><td>Portefeuille</td><td>Croisée, ouverture devant</td><td>Hauteur de la fente</td></tr>
<tr><td>Patineuse</td><td>Courte, très évasée</td><td>Équilibre avec le haut</td></tr>
<tr><td>Maxi</td><td>Jusqu’à la cheville</td><td>Proportion buste-jambes</td></tr>
</table></div>
<h2>Essayer une jupe en pratique</h2>
<ol>
<li>Prenez une photo en pied, de face, chaussures comprises, dans une tenue près du corps.</li>
<li>Enregistrez la photo produit où la jupe est entière et vue de face. Une photo de mannequin aide l’IA à comprendre la longueur.</li>
<li>Dans Fashion Try On, importez la jupe à l’étape 2 avec « Upload », choisissez le genre, puis touchez Try On Outfit. Si la boutique ne propose que la jupe avec un haut, l’essayage reprendra souvent l’ensemble : c’est l’occasion de juger la tenue complète.</li>
</ol>
<h2>Les points de contrôle</h2>
<ol class="checks">
<li><b>L’ourlet</b> : au-dessus du genou, au genou, juste en dessous, à mi-mollet ou à la cheville. Évitez qu’il coupe le mollet au point le plus large si vous voulez allonger la jambe.</li>
<li><b>La taille</b> : une jupe taille haute avec un haut rentré allonge les jambes ; une jupe taille basse déplace le centre de gravité.</li>
<li><b>L’ampleur</b> : regardez si le volume reste équilibré avec vos épaules.</li>
<li><b>La matière</b> : un satin brillant, un tweed structuré et un coton fluide donnent trois humeurs différentes.</li>
</ol>
<h3>Jupe et ensemble</h3>
<p>Dans notre exemple, la photo de départ montre un ensemble veste courte et jupe roses, et le résultat une robe rouge à volants. C’est une bonne façon de comparer : à partir d’une même photo, vous voyez immédiatement si une forme plus longue et plus fluide vous convient mieux qu’une jupe courte.</p>
<h2>Avant d’acheter</h2>
<ul>
<li>Cherchez la longueur de la jupe en centimètres et mesurez sur vous, de la taille jusqu’à l’endroit où vous voulez l’ourlet.</li>
<li>Vérifiez la présence d’une doublure pour les matières légères.</li>
<li>Pour la taille, mesurez votre tour de taille et de hanches : sur une jupe, c’est souvent le tour de hanches qui décide.</li>
</ul>
<h3>Avec quelles chaussures ?</h3>
<p>Une jupe midi ne fonctionne pas de la même façon avec des baskets, des bottes hautes ou des escarpins. Prenez votre photo avec les chaussures que vous porterez le plus souvent : la proportion entre l’ourlet et le pied sera plus fidèle sur le résultat.</p>""",
     faq=[("Quelle longueur de jupe choisir ?", "Cela dépend de votre silhouette et de l’occasion. Comparez sur votre photo une longueur genou, une midi et une maxi : l’ourlet qui ne coupe pas la jambe au point le plus large allonge généralement la silhouette."),
          ("Comment essayer une jupe en ligne ?", "Importez une photo de vous en pied et la photo produit de la jupe dans une app d’essayage virtuel. Le résultat montre la longueur et le volume sur vous."),
          ("Quelle jupe pour le bureau ?", "Une jupe crayon ou trapèze au genou, ou une midi plissée dans une matière mate, se porte facilement au bureau avec un chemisier ou une maille fine.")],
     related=["dresses", "dress-silhouettes", "business-casual"]),

dict(key="knitwear", kind="k1", lang="fr", path="/fr/essayer/pulls-mailles/",
     title="Essayer un pull en ligne : mailles et gilets en essayage virtuel",
     desc="Pull col roulé, gilet, maille côtelée ou pull oversize : comment les essayer virtuellement sur votre photo et juger volume, encolure, longueur et couleur.",
     h1="Essayer un pull ou une maille sur votre photo",
     intro="Un pull peut paraître douillet sur la photo produit et engloutir la silhouette une fois porté. L’essayage virtuel vous montre le volume et l’encolure sur vous avant de commander.",
     img="ex3-result",
     body="""<h2>La maille, un volume difficile à imaginer</h2>
<p>Le pull est le vêtement où l’écart entre la photo produit et la réalité est souvent le plus grand. Une maille épaisse ajoute du volume au buste, une maille fine épouse le corps, et un modèle oversize photographié sur un mannequin très grand peut tomber à mi-cuisse sur vous. À cela s’ajoutent l’encolure et la longueur des manches, qui changent l’allure générale.</p>
<h2>Les familles de mailles</h2>
<div class="table-scroll"><table>
<tr><th>Pièce</th><th>Effet</th><th>À regarder sur l’essayage</th></tr>
<tr><td>Pull col roulé</td><td>Structure le cou, élégant</td><td>Hauteur du col, longueur du cou</td></tr>
<tr><td>Pull col V</td><td>Allonge le buste</td><td>Profondeur du V</td></tr>
<tr><td>Pull col rond oversize</td><td>Décontracté, enveloppant</td><td>Longueur, épaules tombantes</td></tr>
<tr><td>Gilet / cardigan</td><td>Se superpose, polyvalent</td><td>Ouvert ou boutonné, longueur</td></tr>
<tr><td>Maille côtelée fine</td><td>Près du corps</td><td>Effet moulant</td></tr>
<tr><td>Pull court (cropped)</td><td>Met la taille en valeur</td><td>Équilibre avec le bas</td></tr>
</table></div>
<h2>Comment essayer une maille</h2>
<ol>
<li><b>Votre photo</b> : en pied, de face, dans un t-shirt ou un haut fin. Si vous portez déjà un gros pull, l’IA aura du mal à dessiner une maille fine à la place.</li>
<li><b>La photo du pull</b> : vue de face, portée de préférence, car une maille à plat montre mal le tombé. Dans Fashion Try On, importez-la à l’étape 2.</li>
<li><b>Le résultat</b> : comparez deux encolures ou deux couleurs sur la même photo avec « Try Another Outfit ».</li>
</ol>
<h2>Les points de contrôle</h2>
<ol class="checks">
<li><b>La longueur</b> : à la taille, aux hanches ou au milieu des fesses. Elle détermine avec quel bas vous pourrez le porter.</li>
<li><b>Les épaules</b> : une couture tombante donne un effet cocooning, une couture à l’épaule un effet plus net.</li>
<li><b>L’encolure</b> : regardez son effet sur le visage et le cou.</li>
<li><b>La couleur</b> : les tons chauds (camel, rouille, jaune moutarde) et les tons froids (gris perle, marine) ne s’accordent pas au même teint.</li>
</ol>
<h3>Rentré, noué ou par-dessus ?</h3>
<p>Un pull oversize sur un pantalon large peut effacer la silhouette. Rentré à l’avant dans un jean taille haute, il redessine la taille. L’essayage virtuel montre le pull tel qu’il est présenté sur la photo produit : si le mannequin le porte rentré, le résultat le sera probablement aussi. Choisissez donc la photo produit qui correspond à votre façon de le porter.</p>
<h2>Matière et taille</h2>
<p>L’essayage ne dit rien de la douceur ni de la chaleur. Lisez la composition : laine mérinos, cachemire, coton, ou part de synthétique. Pour la taille, comparez la largeur à plat indiquée par le vendeur avec un pull que vous aimez porter, plutôt que de vous fier seulement au S, M ou L.</p>
<h3>Superposer chemise et pull</h3>
<p>Un col de chemise qui dépasse d’un pull col rond ou col V est un classique du business casual. Pour voir l’effet, prenez votre photo avec la chemise que vous comptez porter, puis essayez le pull par-dessus : vous jugerez la hauteur du col et l’accord des couleurs.</p>""",
     faq=[("Comment savoir si un pull oversize me va ?", "Essayez-le virtuellement sur une photo en pied : regardez où il s’arrête sur vos hanches et si les épaules tombantes restent équilibrées avec votre bas."),
          ("Col roulé ou col V : lequel choisir ?", "Le col V allonge le buste et le cou, le col roulé structure et habille. Comparez les deux sur votre photo pour voir lequel met votre visage en valeur."),
          ("Peut-on essayer un gilet virtuellement ?", "Oui. Choisissez une photo produit où le gilet est porté comme vous le porterez, ouvert ou boutonné, et importez-la avec votre photo en pied.")],
     related=["jackets-coats", "tops-tshirts", "weekend-casual"]),

dict(key="tops-tshirts", kind="k1", lang="fr", path="/fr/essayer/tops-t-shirts/",
     title="Essayer tops et t-shirts en ligne : essayage virtuel",
     desc="T-shirt, débardeur, top à manches bouffantes ou caraco : comment essayer virtuellement un haut sur votre photo et choisir coupe, encolure et couleur.",
     h1="Essayer un top ou un t-shirt sur votre photo",
     intro="Les hauts semblent faciles à acheter en ligne, mais la longueur, l’encolure et les manches changent beaucoup l’effet. Notre exemple le montre : un caraco jaune devient un top fleuri à manches bouffantes.",
     img="ex3-result",
     body="""<h2>Des pièces simples, des détails décisifs</h2>
<p>Un t-shirt blanc, un débardeur ou un top imprimé paraissent interchangeables sur une fiche produit. Pourtant, un t-shirt boxy court et un t-shirt long ajusté ne se portent pas avec les mêmes pantalons. Les manches, elles, modifient la ligne des épaules : manches bouffantes, manches courtes, sans manches ou manches longues ne donnent pas la même largeur au buste.</p>
<h2>Un exemple réel</h2>
<p>Sur notre exemple, la photo de départ montre une femme en caraco jaune. Après l’essayage, elle porte un top jaune à fleurs et à manches bouffantes. La couleur reste proche, mais les manches élargissent légèrement les épaules et l’imprimé rend la tenue plus estivale. C’est précisément ce genre de différence que l’on veut voir avant d’acheter.</p>
<h2>Comment essayer un haut</h2>
<ol>
<li>Une photo de face, au minimum jusqu’aux hanches, idéalement en pied pour juger l’ensemble avec votre bas.</li>
<li>Bras légèrement écartés du corps, pour que les manches puissent être placées.</li>
<li>La photo produit du haut vu de face. Dans Fashion Try On, importez-la à l’étape 2, sélectionnez Female, Male ou None, puis touchez Try On Outfit.</li>
</ol>
<h2>Les points de contrôle</h2>
<ol class="checks">
<li><b>La longueur</b> : court (cropped), à la taille, aux hanches. Elle décide si le haut se porte rentré ou par-dessus.</li>
<li><b>L’encolure</b> : ronde, en V, carrée, bateau, dos nu. Chacune modifie la proportion entre le cou, les épaules et le visage.</li>
<li><b>Les manches</b> : leur volume et leur longueur, surtout sur un haut imprimé.</li>
<li><b>La coupe</b> : ajustée, droite ou ample. Une coupe ample rend un pantalon large plus volumineux encore.</li>
<li><b>La couleur</b> : près du visage, c’est elle qui se remarque en premier.</li>
</ol>
<h2>Repères rapides</h2>
<div class="table-scroll"><table>
<tr><th>Haut</th><th>Se porte bien avec</th><th>Point d’attention</th></tr>
<tr><td>T-shirt boxy court</td><td>Jean taille haute, jupe midi</td><td>Longueur par rapport à la taille</td></tr>
<tr><td>T-shirt long ajusté</td><td>Pantalon slim, jupe crayon</td><td>Effet moulant</td></tr>
<tr><td>Débardeur / caraco</td><td>Pantalon large, sous une veste</td><td>Largeur des bretelles</td></tr>
<tr><td>Top à manches bouffantes</td><td>Bas ajusté</td><td>Volume aux épaules</td></tr>
<tr><td>Top en satin</td><td>Pantalon tailleur, jean foncé</td><td>Brillance</td></tr>
</table></div>
<h3>Le t-shirt blanc parfait</h3>
<p>C’est la pièce que tout le monde cherche. Le blanc pur, l’écru et le gris chiné ne se valent pas selon le teint, et la profondeur de l’encolure change tout. Essayez deux ou trois modèles à la suite sur la même photo, puis comparez-les dans l’historique.</p>
<h2>Avant de commander</h2>
<ul>
<li>Regardez le grammage ou l’épaisseur : un coton fin peut être transparent.</li>
<li>Lisez si la coupe est « regular », « slim » ou « oversize » : cela change la taille à commander.</li>
<li>Comparez la longueur indiquée avec un t-shirt que vous portez souvent.</li>
</ul>
<p>Pensez aussi à la saison : un top sans manches sous une veste passe de l’été à la mi-saison, alors qu’un t-shirt épais en coton se porte toute l’année.</p>""",
     faq=[("Comment essayer un t-shirt en ligne ?", "Importez une photo de vous de face et la photo produit du t-shirt dans une app d’essayage virtuel. Vous voyez la coupe, l’encolure et la couleur sur vous."),
          ("Quelle encolure choisir pour un t-shirt ?", "Le col V allonge le cou et le buste, le col rond est plus neutre, le col bateau élargit les épaules. Comparez sur votre photo."),
          ("Un top court me va-t-il ?", "Essayez-le sur une photo en pied avec un bas taille haute : si la limite entre le haut et le bas tombe à la taille, la silhouette paraît équilibrée.")],
     related=["shirts-blouses", "pants-jeans", "weekend-casual"]),

dict(key="suits-blazers", kind="k1", lang="fr", path="/fr/essayer/costumes-blazers/",
     title="Essayer un costume ou un blazer en ligne : essayage virtuel",
     desc="Costume homme, tailleur femme ou blazer seul : comment les essayer virtuellement sur votre photo et juger revers, longueur de veste, couleur et allure.",
     h1="Essayer un costume ou un blazer avant de l’acheter",
     intro="Un costume ou un blazer se remarque surtout par sa ligne : épaules, revers, longueur de veste. L’essayage virtuel vous aide à choisir la coupe et la couleur, pour homme comme pour femme.",
     img="screen-3",
     body="""<h2>Costume, tailleur, blazer</h2>
<p>Le <b>costume</b> associe une veste et un pantalon dans le même tissu. Le <b>tailleur</b> est son pendant féminin, avec pantalon ou jupe. Le <b>blazer</b> se porte seul, sur un jean, un chino ou une robe. Tous partagent les mêmes repères de coupe, et c’est là que l’essayage virtuel est utile : voir si un bleu marine, un gris anthracite ou un beige vous va, et si une veste croisée vous élargit trop.</p>
<h2>Comment essayer un costume</h2>
<ol>
<li><b>Votre photo</b> : en pied, debout, de face, les bras le long du corps légèrement écartés. Une chemise ou un t-shirt près du corps donne la meilleure base.</li>
<li><b>La photo produit</b> : le costume complet porté par un mannequin, de face, veste boutonnée. Pour un blazer seul, choisissez une photo où il est porté.</li>
<li><b>Le genre</b> : dans Fashion Try On, l’étape 3 propose Female, Male ou None. Choisissez celui qui correspond au modèle pour que la coupe soit placée correctement, puis touchez Try On Outfit.</li>
</ol>
<h2>Les points de contrôle</h2>
<ol class="checks">
<li><b>Les épaules</b> : structurées et nettes, ou naturelles et souples. Elles définissent le caractère de la veste.</li>
<li><b>Les revers</b> : crantés (classiques), en pointe (plus habillés), châle (soirée). Leur largeur se juge par rapport à votre carrure.</li>
<li><b>La longueur de la veste</b> : elle couvre généralement le bas des fesses sur un costume classique ; un blazer court est plus moderne.</li>
<li><b>Le boutonnage</b> : droit à un ou deux boutons, ou croisé. Le croisé ajoute de la largeur au buste.</li>
<li><b>La couleur</b> : marine, gris, noir, beige ou vert. Le noir est plutôt réservé au soir ; le marine et le gris sont les plus polyvalents.</li>
</ol>
<h2>Quel costume pour quelle occasion ?</h2>
<div class="table-scroll"><table>
<tr><th>Occasion</th><th>Couleur courante</th><th>Coupe</th></tr>
<tr><td>Entretien d’embauche</td><td>Marine, gris moyen</td><td>Droite, sobre</td></tr>
<tr><td>Mariage de jour</td><td>Bleu clair, beige, gris clair</td><td>Légère, matière plus souple</td></tr>
<tr><td>Soirée</td><td>Noir, bleu nuit</td><td>Revers en pointe ou châle</td></tr>
<tr><td>Bureau business casual</td><td>Blazer seul, tons neutres</td><td>Déstructurée</td></tr>
</table></div>
<h3>Le blazer, pièce passe-partout</h3>
<p>Un blazer marine sur un jean brut, un blazer beige sur une robe fluide, un blazer oversize sur un t-shirt : les combinaisons sont nombreuses. Essayez le même blazer avec deux photos différentes de vous, l’une en jean, l’autre en robe, pour voir laquelle vous convainc.</p>
<h2>La taille, une affaire de mesures</h2>
<p>L’essayage montre la ligne, pas l’ajustement. Les tailles de veste homme se donnent en tour de poitrine : un 40 américain ou britannique correspond à un 50 européen. Mesurez-vous et consultez le guide de la marque ; une retouche des manches ou de l’ourlet est courante sur un costume.</p>
<p>Enfin, pensez aux retouches : un ourlet de pantalon ou une longueur de manche se reprennent facilement chez un retoucheur, des épaules trop larges beaucoup moins. Choisissez donc la taille d’après la carrure.</p>""",
     faq=[("Comment choisir la couleur de son costume ?", "Le bleu marine et le gris moyen conviennent à la plupart des occasions et des teints. Essayez-les sur votre photo pour voir lequel vous met le plus en valeur."),
          ("Peut-on essayer un costume homme virtuellement ?", "Oui. Importez une photo de vous en pied et la photo produit du costume porté, puis choisissez Male à l’étape du genre pour une coupe placée correctement."),
          ("Quelle longueur de veste de costume ?", "Sur un costume classique, la veste couvre généralement les fesses ; un modèle plus court donne une allure plus moderne. Comparez sur votre photo."),
          ("À quelle taille européenne correspond une veste 42 US ?", "Une veste homme 42 US ou UK correspond généralement à un 52 européen. Vérifiez toujours le guide de la marque.")],
     related=["job-interview", "mens-virtual-try-on", "business-casual"]),

dict(key="wedding-guest", kind="k2", lang="fr", path="/fr/tenues/invitee-mariage/",
     title="Tenue invitée mariage : idées et conseils pour bien choisir",
     desc="Quelle tenue pour un mariage ? Robe, combinaison ou costume, couleurs à éviter, codes selon l’heure et le lieu, et comment essayer le look sur votre photo.",
     h1="Tenue d’invitée de mariage : bien choisir et l’essayer avant",
     intro="Un mariage impose des codes implicites : ne pas éclipser les mariés, respecter le lieu et l’heure, rester à l’aise toute la journée. Voici comment trouver la bonne tenue, et la voir sur vous avant de la commander.",
     img="ex1-result",
     body="""<h2>Les codes à connaître</h2>
<ul>
<li><b>Le blanc</b>, l’ivoire et le crème restent réservés à la mariée dans la plupart des cérémonies. Évitez aussi les tenues trop pâles qui, en photo, paraissent blanches.</li>
<li><b>Le noir</b> est de plus en plus accepté, surtout en soirée, mais égayez-le d’accessoires colorés pour un mariage de jour.</li>
<li><b>Le dress code</b> du faire-part prime toujours : « tenue de cocktail », « tenue de soirée », « champêtre chic » n’impliquent pas la même chose.</li>
<li><b>La cérémonie religieuse</b> peut demander des épaules couvertes : prévoyez une étole ou une veste légère.</li>
</ul>
<h2>Selon le moment et le lieu</h2>
<div class="table-scroll"><table>
<tr><th>Type de mariage</th><th>Idées de tenues femme</th><th>Idées de tenues homme</th></tr>
<tr><td>Mairie, journée</td><td>Robe midi, tailleur pantalon clair</td><td>Costume clair, blazer et chino</td></tr>
<tr><td>Champêtre, jardin</td><td>Robe fluide fleurie, combinaison</td><td>Costume en lin ou coton, sans cravate</td></tr>
<tr><td>Chic en soirée</td><td>Robe longue, robe satinée</td><td>Costume sombre, cravate</td></tr>
<tr><td>Bord de mer</td><td>Robe légère, couleurs vives</td><td>Pantalon léger, chemise en lin</td></tr>
</table></div>
<h2>Les couleurs qui fonctionnent</h2>
<p>Le rouge, le vert sauge, le bleu ciel, le rose poudré, le terracotta ou le jaune donnent de belles photos sans voler la vedette. Les imprimés fleuris conviennent très bien aux mariages de jour. Notre exemple montre une robe rouge à volants : une couleur franche et festive, mais un tissu léger qui reste adapté à un mariage d’été.</p>
<h2>Essayer sa tenue avant de commander</h2>
<p>Pour un mariage, on commande souvent plusieurs robes pour n’en garder qu’une. L’essayage virtuel permet de faire un premier tri. Dans Fashion Try On, importez votre photo en pied, puis la photo produit de chaque robe repérée, et comparez les résultats dans l’historique. Enregistrez vos favoris dans Photos pour demander l’avis d’un proche.</p>
<ol class="checks">
<li><b>La couleur en photo</b> : regardez si elle risque de paraître blanche ou trop pâle.</li>
<li><b>La longueur</b> : adaptée au lieu (gazon, escaliers, piste de danse).</li>
<li><b>Les épaules</b> : couvertes ou non selon la cérémonie.</li>
<li><b>Le confort supposé</b> : une robe très ajustée se porte longtemps assise au dîner.</li>
</ol>
<h3>Accessoires et derniers détails</h3>
<p>Les chaussures doivent tenir jusqu’au bout de la nuit : talons larges pour un jardin, ballerines de rechange dans le sac. Une veste ou un châle complète la tenue pour la soirée. Et vérifiez les délais de livraison et de retour du vendeur : mieux vaut commander tôt, pour avoir le temps d’échanger si la taille ne convient pas.</p>
<h3>Pour les hommes invités</h3>
<p>Un costume bleu clair, beige ou gris clair convient bien à un mariage de jour, un costume sombre au soir. Une cravate ou un nœud papillon dépend du dress code ; à défaut, une chemise blanche bien repassée et une pochette suffisent à habiller la tenue. Les mêmes règles de couleur s’appliquent : évitez le costume blanc, sauf demande explicite des mariés.</p>""",
     faq=[("Quelle tenue porter à un mariage en tant qu’invitée ?", "Une robe midi ou longue, une combinaison ou un tailleur pantalon dans une couleur autre que le blanc, adaptés au dress code et au lieu indiqués sur le faire-part."),
          ("Peut-on porter du noir à un mariage ?", "De plus en plus, oui, surtout en soirée. Pour un mariage de jour, ajoutez des accessoires colorés et vérifiez qu’aucun code familial ou religieux ne s’y oppose."),
          ("Quelles couleurs éviter pour un mariage ?", "Le blanc, l’ivoire, le crème et les tons très pâles qui paraissent blancs en photo. Certaines familles évitent aussi le rouge ou le noir : renseignez-vous."),
          ("Comment savoir si une robe de mariage invitée me va avant de l’acheter ?", "Essayez-la virtuellement sur votre photo en pied pour juger la coupe, la longueur et la couleur, puis vérifiez la taille avec vos mensurations.")],
     related=["dresses", "dress-silhouettes", "party"]),

dict(key="job-interview", kind="k2", lang="fr", path="/fr/tenues/entretien-embauche/",
     title="Tenue entretien d’embauche : que porter selon le secteur",
     desc="Que porter pour un entretien d’embauche ? Tenues selon le secteur, couleurs sobres, erreurs à éviter, et comment tester votre tenue sur votre photo avant.",
     h1="Quelle tenue pour un entretien d’embauche ?",
     intro="La bonne tenue d’entretien n’est pas forcément la plus habillée : c’est celle qui correspond à l’entreprise, un cran au-dessus de ce que portent les équipes. Voici comment la choisir et la vérifier avant le jour J.",
     img="ex2-result",
     body="""<h2>La règle d’or : se renseigner, puis viser un cran au-dessus</h2>
<p>Regardez les photos de l’équipe sur le site de l’entreprise, sur son profil LinkedIn ou ses réseaux sociaux. Une banque, un cabinet d’avocats et une start-up n’ont pas les mêmes codes. L’idée est de s’habiller légèrement plus formellement que le quotidien des salariés : assez pour montrer du sérieux, pas au point de paraître déguisé.</p>
<h2>Tenues selon le secteur</h2>
<div class="table-scroll"><table>
<tr><th>Secteur</th><th>Tenue conseillée</th><th>À éviter</th></tr>
<tr><td>Finance, droit, conseil</td><td>Costume ou tailleur sombre, chemise claire</td><td>Couleurs vives, baskets</td></tr>
<tr><td>Commerce, relation client</td><td>Pantalon à pinces ou jupe, chemisier, blazer</td><td>Tenue trop décontractée</td></tr>
<tr><td>Tech, start-up</td><td>Chino ou jean brut, chemise ou maille fine</td><td>Costume trois-pièces, sweat à capuche</td></tr>
<tr><td>Création, mode, communication</td><td>Pièce forte maîtrisée sur une base sobre</td><td>Accumulation de tendances</td></tr>
<tr><td>Artisanat, industrie</td><td>Pantalon net, chemise ou polo propre</td><td>Tenue de soirée</td></tr>
</table></div>
<h2>Couleurs et matières</h2>
<p>Le bleu marine, le gris, le beige et le blanc sont des valeurs sûres : ils inspirent confiance sans distraire. Une touche de couleur (un chemisier vert d’eau, une cravate bordeaux) personnalise la tenue. Privilégiez les matières mates et peu froissables : un chemisier en soie bien coupé fonctionne, une chemise en lin froissée moins.</p>
<h2>La check-list de la veille</h2>
<ol class="checks">
<li><b>Tout est repassé</b> et propre, y compris les chaussures.</li>
<li><b>Vous êtes à l’aise assis</b> : une jupe trop courte ou une veste trop serrée se remarquent pendant une heure d’entretien.</li>
<li><b>Les accessoires sont discrets</b> : bijoux simples, sac sobre, parfum léger.</li>
<li><b>La tenue fonctionne en visio</b> : un haut uni passe mieux à l’écran que de fines rayures, qui peuvent scintiller.</li>
</ol>
<h2>Tester sa tenue sur sa photo</h2>
<p>Si vous hésitez entre deux blazers ou deux chemisiers vus en ligne, l’essayage virtuel aide à trancher sans multiplier les commandes. Avec Fashion Try On, importez une photo de vous en pied, puis la photo produit de chaque pièce, et comparez. La collection intégrée propose aussi des chemises classiques comme White Silk Blouse ou Black Formal Shirt pour vous faire une idée.</p>
<h3>Et pour un entretien en visio ?</h3>
<p>Seul le haut se voit, mais habillez-vous entièrement : on se tient mieux. Évitez le blanc pur face à une fenêtre lumineuse et les motifs trop serrés. Testez la tenue à la caméra la veille, avec le même éclairage.</p>
<h2>Les erreurs les plus fréquentes</h2>
<ul>
<li>Porter une pièce neuve jamais essayée : on découvre un col qui gratte en plein entretien.</li>
<li>Choisir une tenue trop habillée pour une petite structure décontractée.</li>
<li>Négliger les chaussures, souvent la première chose remarquée.</li>
</ul>
<p>Gardez une photo de votre tenue finale : si vous êtes rappelé pour un second entretien, vous pourrez varier une pièce tout en restant dans le même registre.</p>""",
     faq=[("Que porter pour un entretien d’embauche ?", "Une tenue un cran plus formelle que celle des salariés de l’entreprise, dans des couleurs sobres (marine, gris, beige, blanc), propre, repassée et confortable."),
          ("Faut-il un costume pour un entretien ?", "Dans la finance, le droit ou le conseil, oui en général. Dans la tech ou les métiers créatifs, un blazer sur un chino ou un jean brut suffit souvent."),
          ("Peut-on aller en jean à un entretien d’embauche ?", "Dans les secteurs décontractés, un jean brut, sans délavage ni trou, avec une chemise et un blazer est acceptable. Ailleurs, préférez un pantalon de ville."),
          ("Quelle tenue pour un entretien en visio ?", "Un haut uni et net, sans motifs serrés, dans une couleur qui contraste avec votre fond. Testez à la caméra la veille.")],
     related=["suits-blazers", "business-casual", "shirts-blouses"]),

dict(key="date-night", kind="k2", lang="fr", path="/fr/tenues/rendez-vous-amoureux/",
     title="Tenue pour un rendez-vous amoureux : idées selon le lieu",
     desc="Que porter pour un premier rendez-vous ? Idées de tenues selon le lieu (restaurant, bar, balade, cinéma), conseils pour rester soi-même et essayer le look.",
     h1="Quelle tenue pour un rendez-vous amoureux ?",
     intro="Pour un rendez-vous, la tenue idéale vous ressemble et vous laisse l’esprit libre. Choisissez-la en fonction du lieu, puis vérifiez-la sur vous avant le grand soir.",
     img="ex2-result",
     body="""<h2>Le bon réflexe : partir du lieu</h2>
<p>Un dîner dans un restaurant chic, un verre en terrasse, une expo ou une balade au bord de l’eau ne demandent pas la même tenue. Trop habillé dans un bar de quartier, on se sent mal à l’aise ; trop décontracté dans un restaurant étoilé, aussi. Si vous ne connaissez pas le lieu, regardez ses photos en ligne.</p>
<div class="table-scroll"><table>
<tr><th>Lieu</th><th>Idées femme</th><th>Idées homme</th></tr>
<tr><td>Restaurant</td><td>Robe midi, top satiné et pantalon large</td><td>Chemise ajustée, pantalon de ville, blazer</td></tr>
<tr><td>Bar, terrasse</td><td>Jean foncé, blouse, veste courte</td><td>Jean brut, chemise ou maille fine</td></tr>
<tr><td>Balade, parc</td><td>Robe fluide, baskets propres</td><td>Chino, t-shirt de qualité, veste légère</td></tr>
<tr><td>Cinéma, expo</td><td>Pull fin, jupe ou jean, bottines</td><td>Pull col rond, pantalon, chaussures en cuir</td></tr>
</table></div>
<h2>Rester soi-même</h2>
<p>Un premier rendez-vous n’est pas le moment d’étrenner un style que vous ne portez jamais. Choisissez une version un peu plus soignée de ce que vous aimez au quotidien. Si vous aimez les couleurs, osez une pièce forte ; si vous préférez la sobriété, misez sur une belle matière ou une coupe impeccable.</p>
<h2>Les détails qui comptent</h2>
<ol class="checks">
<li><b>Le confort</b> : vous allez marcher, vous asseoir, peut-être danser. Évitez les chaussures neuves.</li>
<li><b>La météo</b> : prévoyez une couche pour la fin de soirée.</li>
<li><b>Une couleur qui vous éclaire</b> : près du visage, elle compte plus que la marque ou la tendance.</li>
<li><b>Une pièce qui vous donne confiance</b> : un chemisier que l’on vous complimente souvent, une veste qui vous va parfaitement.</li>
</ol>
<h2>Essayer le look avant le soir</h2>
<p>Vous avez repéré un top en satin rose ou une blouse fleurie en ligne, mais vous ne savez pas s’il vous ira ? Importez votre photo et celle du vêtement dans Fashion Try On pour voir le résultat, puis essayez une alternative avec « Try Another Outfit ». Si la commande arrive à temps, vous saurez déjà ce que vous portez.</p>
<h3>Le rendez-vous qui suit le travail</h3>
<p>Quand on enchaîne bureau et rendez-vous, un seul changement suffit souvent : remplacer le blazer par une veste en cuir, ajouter des boucles d’oreilles, changer de chaussures. Pensez à une base qui fonctionne dans les deux contextes, comme un pantalon noir bien coupé ou une robe droite unie.</p>
<h2>Les erreurs à éviter</h2>
<ul>
<li>Une tenue qui demande des réajustements permanents (bretelles qui glissent, jupe qui remonte).</li>
<li>Un parfum trop présent.</li>
<li>Une tenue pensée pour impressionner plutôt que pour vous ressembler.</li>
</ul>
<h3>Pour les hommes</h3>
<p>Une chemise bien coupée dans une couleur qui vous va, un jean brut ou un pantalon de ville et des chaussures propres suffisent dans la plupart des lieux. Une maille fine ou une veste légère complète la tenue pour la soirée. Le soin compte plus que la marque : vêtements repassés, à votre taille, sans usure visible.</p>""",
     faq=[("Que porter pour un premier rendez-vous ?", "Une version soignée de votre style habituel, adaptée au lieu : robe midi ou chemise ajustée au restaurant, jean foncé et blouse ou chemise pour un verre."),
          ("Faut-il s’habiller chic pour un rendez-vous au restaurant ?", "Adaptez-vous au restaurant : regardez ses photos en ligne. Une tenue légèrement plus habillée que d’habitude est rarement un mauvais choix."),
          ("Quelle couleur porter pour un rendez-vous ?", "Celle qui vous met en valeur. Le rouge, le bordeaux et le bleu nuit sont des classiques du soir, mais une couleur qui éclaire votre teint compte plus qu’une règle.")],
     related=["party", "dresses", "shirts-blouses"]),

dict(key="city-vacation", kind="k2", lang="fr", path="/fr/tenues/city-break-vacances-ville/",
     title="Tenues pour un city break : valise et looks de vacances en ville",
     desc="Que mettre dans sa valise pour un city break ? Pièces polyvalentes, tenues pour marcher toute la journée, visites et dîners, et comment tester les looks avant.",
     h1="Quelles tenues pour un week-end ou des vacances en ville ?",
     intro="Visiter une ville, c’est marcher des heures, entrer dans des musées et parfois des églises, puis dîner le soir. Une petite valise bien pensée suffit, à condition de choisir des pièces qui se combinent.",
     img="ex3-result",
     body="""<h2>Le principe de la valise capsule</h2>
<p>Pour un city break de trois ou quatre jours, l’idée est d’emporter peu de pièces qui se portent toutes ensemble. Choisissez deux ou trois couleurs de base (marine, beige, blanc, noir) et une ou deux couleurs d’accent. Chaque haut doit aller avec chaque bas.</p>
<h2>Exemple de valise pour quatre jours</h2>
<ul>
<li><b>Bas</b> : un jean droit, un pantalon fluide ou une jupe midi.</li>
<li><b>Hauts</b> : deux t-shirts de qualité, une chemise ou une blouse, une maille fine.</li>
<li><b>Une robe</b> polyvalente, portable de jour avec des baskets et le soir avec des sandales.</li>
<li><b>Une veste</b> : trench, veste en jean ou blazer souple selon la saison.</li>
<li><b>Chaussures</b> : une paire confortable déjà faite au pied, une paire plus habillée.</li>
</ul>
<h2>Selon la saison et la destination</h2>
<div class="table-scroll"><table>
<tr><th>Saison</th><th>Pièces clés</th><th>À ne pas oublier</th></tr>
<tr><td>Printemps</td><td>Trench, chemise, jean</td><td>Une maille pour les soirées fraîches</td></tr>
<tr><td>Été</td><td>Robes légères, tops fleuris, lin</td><td>Une étole pour les lieux de culte</td></tr>
<tr><td>Automne</td><td>Pull fin, veste, bottines</td><td>Un parapluie compact</td></tr>
<tr><td>Hiver</td><td>Manteau chaud, col roulé, superpositions</td><td>Bonnet, gants, chaussettes chaudes</td></tr>
</table></div>
<h2>Les points de contrôle avant de partir</h2>
<ol class="checks">
<li><b>Vous pouvez marcher 15 000 pas</b> avec vos chaussures : testez-les avant.</li>
<li><b>Une tenue couvre les épaules et les genoux</b> pour visiter églises, mosquées ou certains musées.</li>
<li><b>Chaque pièce se combine</b> avec au moins deux autres.</li>
<li><b>Une tenue est prévue pour le soir</b> : une robe, une chemise plus habillée ou un blazer.</li>
</ol>
<h2>Tester les combinaisons avant de faire la valise</h2>
<p>Si vous achetez une ou deux pièces pour le voyage, profitez-en pour vérifier qu’elles s’intègrent à ce que vous avez déjà. Prenez une photo de vous en pied avec votre jean ou votre pantalon de voyage, puis importez dans Fashion Try On le top ou la robe repérés en ligne. Vous verrez si la couleur s’accorde avant la commande, et vous pourrez enregistrer les résultats pour composer votre valise.</p>
<h3>Photos de voyage</h3>
<p>Les couleurs unies et lumineuses (jaune, rouge, bleu vif, blanc) ressortent bien sur des façades anciennes ou des paysages urbains. Un imprimé fleuri, comme le top jaune de notre exemple, donne un air estival aux photos sans demander beaucoup d’accessoires.</p>
<h2>Les erreurs fréquentes</h2>
<ul>
<li>Emporter des pièces « au cas où » qui ne vont avec rien.</li>
<li>Partir avec des chaussures neuves.</li>
<li>Oublier les matières qui froissent peu : en valise, le lin froisse beaucoup, la maille et le jersey beaucoup moins.</li>
</ul>
<h3>Préparer ses tenues à l’avance</h3>
<p>Avant de partir, composez une tenue par jour et une pour le soir, et prenez-les en photo. Sur place, vous gagnez du temps chaque matin et vous voyez tout de suite si une pièce ne sert à rien : elle peut rester à la maison.</p>""",
     faq=[("Que mettre dans sa valise pour un city break ?", "Quelques pièces qui se combinent toutes : un jean, un pantalon ou une jupe, deux ou trois hauts, une robe polyvalente, une veste et deux paires de chaussures confortables."),
          ("Quelles chaussures pour visiter une ville à pied ?", "Des baskets ou des chaussures déjà portées et confortables. Gardez une paire plus habillée pour le soir si la place le permet."),
          ("Comment s’habiller pour visiter une église ou une mosquée ?", "Couvrez les épaules et les genoux ; une étole ou un foulard dans le sac permet de s’adapter rapidement.")],
     related=["weekend-casual", "tops-tshirts", "jackets-coats"]),

dict(key="business-casual", kind="k2", lang="fr", path="/fr/tenues/business-casual/",
     title="Tenue business casual : le style décontracté chic au bureau",
     desc="Le business casual expliqué : pièces de base, exemples de tenues femme et homme, limites à ne pas franchir au bureau, et comment essayer les looks sur vous.",
     h1="Business casual : comment s’habiller au bureau",
     intro="Le business casual, ou « décontracté chic » au bureau, se situe entre le costume et la tenue du week-end. Ses contours sont flous : voici des repères concrets pour composer des tenues qui fonctionnent.",
     img="ex2-result",
     body="""<h2>Ce que recouvre le business casual</h2>
<p>Le principe : abandonner le costume-cravate ou le tailleur strict, sans tomber dans le jogging. On garde des coupes nettes et des matières de qualité, mais on autorise le chino, la maille, le blazer déstructuré et parfois le jean foncé. Chaque entreprise place le curseur différemment : observez vos collègues et vos supérieurs.</p>
<h2>Les pièces de base</h2>
<div class="table-scroll"><table>
<tr><th>Catégorie</th><th>Femme</th><th>Homme</th></tr>
<tr><td>Bas</td><td>Pantalon à pinces, jupe midi, jean brut</td><td>Chino, pantalon en laine, jean brut</td></tr>
<tr><td>Hauts</td><td>Chemisier, blouse, maille fine, t-shirt de qualité</td><td>Chemise Oxford, polo en maille, pull col rond</td></tr>
<tr><td>Couches</td><td>Blazer, gilet long, veste en tweed</td><td>Blazer déstructuré, cardigan, surchemise</td></tr>
<tr><td>Chaussures</td><td>Mocassins, ballerines, bottines, baskets en cuir</td><td>Derbies, mocassins, baskets en cuir unies</td></tr>
</table></div>
<h2>Cinq tenues faciles</h2>
<ol>
<li>Chemise rayée, pantalon droit beige, mocassins.</li>
<li>Pull col rond fin, jupe plissée midi, bottines.</li>
<li>Blouse imprimée, blazer marine, jean brut.</li>
<li>Chemise Oxford bleu ciel, chino gris, derbies.</li>
<li>T-shirt blanc de qualité, blazer gris, pantalon noir, baskets en cuir.</li>
</ol>
<h2>Les limites à ne pas franchir</h2>
<ol class="checks">
<li><b>Pas de vêtements usés</b> : jean délavé ou troué, t-shirt détendu.</li>
<li><b>Pas de tenue de sport ni de plage</b> : tongs, shorts de sport, sweat à capuche, sauf culture d’entreprise très décontractée.</li>
<li><b>Pas de logos géants</b> ni de messages imprimés.</li>
<li><b>Un vêtement qui tombe bien</b> : la décontraction n’excuse pas une pièce trop grande ou froissée.</li>
</ol>
<h2>Essayer avant d’acheter</h2>
<p>Construire une garde-robe business casual se fait souvent pièce par pièce, en ligne. Avant d’ajouter un blazer ou un chemisier au panier, vérifiez qu’il vous va et qu’il s’accorde avec vos bas habituels. Dans Fashion Try On, importez une photo de vous dans votre pantalon de bureau préféré, puis la photo produit de la nouvelle pièce. La collection intégrée propose aussi des chemises comme Striped Button-Up ou Checkered Shirt pour vous faire une idée.</p>
<h3>Le vendredi, encore plus décontracté ?</h3>
<p>Dans beaucoup d’entreprises, le vendredi autorise le jean et les baskets. Gardez quand même une pièce structurée, une chemise ou une veste, si vous avez une réunion avec un client.</p>
<h2>Le bon équilibre</h2>
<p>Un bon repère : associer une pièce habillée et une pièce décontractée. Un blazer sur un jean, un chemisier en soie avec un chino, des mocassins avec un pantalon fluide. Si toutes les pièces sont habillées, vous êtes en tenue formelle ; si toutes sont décontractées, vous êtes en tenue de week-end.</p>
<h3>Une garde-robe qui se combine</h3>
<p>Commencez par deux pantalons neutres, trois ou quatre hauts et un blazer : vous obtenez déjà une dizaine de tenues différentes. Ajoutez ensuite des pièces de couleur, une à la fois, en vérifiant qu’elles s’accordent avec ce que vous possédez.</p>""",
     faq=[("Qu’est-ce que la tenue business casual ?", "Une tenue de bureau plus détendue que le costume ou le tailleur : chino ou pantalon de ville, chemise, maille fine, blazer déstructuré, parfois jean foncé."),
          ("Peut-on porter un jean en business casual ?", "Souvent oui, s’il est foncé, bien coupé, sans délavage ni trou, et associé à une pièce plus habillée comme une chemise ou un blazer."),
          ("Les baskets sont-elles acceptées en business casual ?", "Des baskets en cuir unies et propres sont acceptées dans beaucoup d’entreprises ; évitez les baskets de sport colorées.")],
     related=["job-interview", "suits-blazers", "shirts-blouses"]),

dict(key="party", kind="k2", lang="fr", path="/fr/tenues/tenue-soiree/",
     title="Tenue de soirée : idées de looks pour faire la fête",
     desc="Que porter en soirée ? Idées de tenues selon le dress code (cocktail, chic, à thème, réveillon), matières qui brillent, erreurs à éviter, et essayage sur photo.",
     h1="Quelle tenue pour une soirée ?",
     intro="Anniversaire, soirée d’entreprise, réveillon ou fête entre amis : chaque soirée a son ambiance. Une tenue réussie s’y accorde, vous laisse danser et donne de belles photos.",
     img="ex1-result",
     body="""<h2>Décoder l’invitation</h2>
<div class="table-scroll"><table>
<tr><th>Mention</th><th>Ce que cela signifie</th><th>Idées</th></tr>
<tr><td>Tenue de cocktail</td><td>Habillé mais pas formel</td><td>Robe courte ou midi, costume sans cravate</td></tr>
<tr><td>Tenue de soirée</td><td>Formel</td><td>Robe longue, smoking ou costume sombre</td></tr>
<tr><td>Chic décontracté</td><td>Soigné sans être habillé</td><td>Pantalon large et top satiné, blazer sur jean foncé</td></tr>
<tr><td>Soirée à thème</td><td>Respecter le thème</td><td>Une pièce forte sur une base simple</td></tr>
</table></div>
<p>Sans mention particulière, regardez le lieu et l’heure. Un appartement entre amis appelle une tenue détendue avec un détail festif ; une salle louée pour un anniversaire autorise davantage.</p>
<h2>Les matières et couleurs de fête</h2>
<p>Le satin, le velours, les sequins, le lamé et la soie captent la lumière et donnent tout de suite un air festif. Le noir, le bordeaux, le bleu nuit, le vert émeraude et le rouge sont des classiques du soir. Une seule pièce brillante suffit souvent : un top à sequins sur un pantalon noir est plus facile à porter qu’une tenue entièrement pailletée.</p>
<h2>Idées de tenues</h2>
<ul>
<li><b>Robe nuisette en satin</b> avec une veste en cuir et des bottines.</li>
<li><b>Pantalon large noir</b>, top à sequins et escarpins.</li>
<li><b>Robe à volants</b> dans une couleur franche, comme la robe rouge de notre exemple, pour une fête d’été.</li>
<li><b>Chemise en satin</b> rose ou noire sur un pantalon de ville, pour homme comme pour femme.</li>
<li><b>Costume en velours</b> bleu nuit, avec un col roulé fin plutôt qu’une chemise.</li>
</ul>
<h2>La check-list avant de sortir</h2>
<ol class="checks">
<li><b>Vous pouvez danser</b> : ni robe qui remonte à chaque pas, ni chaussures impossibles.</li>
<li><b>La tenue supporte la chaleur</b> d’une salle pleine : évitez la laine épaisse.</li>
<li><b>Un manteau adapté</b> pour l’aller et le retour en hiver.</li>
<li><b>Le rendu en photo</b> : les flashs révèlent certaines transparences.</li>
</ol>
<h2>Essayer sa tenue de soirée</h2>
<p>Les pièces de fête sont souvent achetées pour une seule occasion, d’où l’intérêt de bien choisir du premier coup. Avant de commander, importez votre photo en pied et la photo produit de la robe ou du top dans Fashion Try On. Comparez deux couleurs ou deux coupes, enregistrez les résultats et envoyez-les à vos amis pour qu’ils votent.</p>
<h3>Le cas du réveillon</h3>
<p>Pour le 31 décembre, on ose plus de brillance qu’à n’importe quel autre moment de l’année. Si le réveillon se passe à la maison, une belle matière (velours, satin) dans une coupe confortable vaut mieux qu’une tenue trop formelle dans laquelle on ne peut pas s’asseoir.</p>
<h2>Les erreurs à éviter</h2>
<ul>
<li>Cumuler plusieurs pièces fortes : un imprimé, des sequins et une couleur vive à la fois.</li>
<li>Choisir une tenue trop habillée pour une soirée décontractée.</li>
<li>Oublier la météo : une robe légère en décembre demande un vrai manteau.</li>
</ul>
<p>Pour une soirée d’entreprise, restez un cran en dessous du dress code d’une fête entre amis : une pièce brillante, oui, une tenue très courte ou très décolletée, moins.</p>""",
     faq=[("Que signifie « tenue de cocktail » ?", "Une tenue habillée mais pas formelle : robe courte ou midi pour les femmes, costume sans cravate ou blazer et pantalon de ville pour les hommes."),
          ("Quelle tenue pour une soirée entre amis ?", "Une base simple (jean foncé ou pantalon noir) avec une pièce festive : top satiné, chemise en soie, bijoux ou veste en velours."),
          ("Comment porter des sequins sans en faire trop ?", "Limitez-les à une seule pièce, un top ou une jupe, et associez-la à des pièces unies et sobres.")],
     related=["date-night", "wedding-guest", "dresses"]),

dict(key="weekend-casual", kind="k2", lang="fr", path="/fr/tenues/tenue-decontractee-week-end/",
     title="Tenue décontractée du week-end : idées simples et stylées",
     desc="Idées de tenues décontractées pour le week-end : brunch, courses, balade, sortie en famille. Pièces de base, combinaisons faciles, et essayage sur votre photo.",
     h1="Tenues décontractées pour le week-end",
     intro="Le week-end, on veut être à l’aise sans avoir l’air négligé. Quelques bonnes pièces de base et deux ou trois combinaisons fiables suffisent à composer des tenues faciles et réussies.",
     img="ex3-result",
     body="""<h2>Les pièces de base d’une garde-robe décontractée</h2>
<ul>
<li><b>Un jean</b> qui vous va parfaitement, droit ou large.</li>
<li><b>Des t-shirts de qualité</b> unis : blanc, gris, marine, noir.</li>
<li><b>Une chemise à carreaux ou une surchemise</b>, à porter ouverte.</li>
<li><b>Une maille</b> : sweat simple, pull col rond, gilet.</li>
<li><b>Une robe facile</b> en jersey ou en coton, ou une jupe midi.</li>
<li><b>Une veste</b> : jean, blouson, trench court.</li>
<li><b>Des baskets</b> propres et unies.</li>
</ul>
<h2>Idées selon le programme</h2>
<div class="table-scroll"><table>
<tr><th>Programme</th><th>Tenue</th><th>Le petit plus</th></tr>
<tr><td>Brunch</td><td>Blouse fleurie, jean droit, sandales</td><td>Lunettes de soleil, sac en paille</td></tr>
<tr><td>Courses, marché</td><td>T-shirt, pantalon large, baskets</td><td>Tote bag, casquette</td></tr>
<tr><td>Balade en forêt</td><td>Pull, jean, chaussures de marche</td><td>Veste coupe-vent</td></tr>
<tr><td>Sortie en famille</td><td>Robe en jersey, baskets, veste en jean</td><td>Gilet dans le sac</td></tr>
<tr><td>Café, librairie</td><td>Chemise à carreaux ouverte, t-shirt blanc, chino</td><td>Montre, bonnet en hiver</td></tr>
</table></div>
<h2>Décontracté, mais soigné</h2>
<ol class="checks">
<li><b>Des vêtements à votre taille</b> : un t-shirt trop grand fait négligé, un t-shirt ajusté ou volontairement boxy fait choisi.</li>
<li><b>Des couleurs qui s’accordent</b> : deux neutres et une couleur suffisent.</li>
<li><b>Une pièce qui structure</b> : une veste, une ceinture, un beau sac.</li>
<li><b>Des chaussures propres</b> : elles font souvent la différence entre détendu et négligé.</li>
</ol>
<h2>Renouveler ses basiques en ligne</h2>
<p>Les pièces décontractées sont celles que l’on achète le plus souvent en ligne, parfois sans réfléchir. Prendre une minute pour les essayer sur sa photo évite les achats qui dorment au fond du placard. Dans Fashion Try On, importez une photo de vous en jean, puis la photo d’un top, d’une chemise ou d’une maille repérés en boutique : vous voyez si la couleur et la coupe s’intègrent à votre style.</p>
<h3>Le top qui change tout</h3>
<p>Notre exemple le montre : passer d’un caraco jaune uni à un top jaune fleuri à manches bouffantes suffit à transformer une tenue simple en look de brunch. Sur une base jean, un seul haut bien choisi fait l’essentiel du travail.</p>
<h2>Les pièges du week-end</h2>
<ul>
<li>Le jogging porté hors de la maison sans intention : préférez un pantalon en maille plus structuré.</li>
<li>Les vêtements délavés ou déformés « parce que c’est le week-end ».</li>
<li>Oublier une couche : les matinées et les soirées sont souvent plus fraîches qu’on ne le pense.</li>
</ul>
<h3>Une tenue de base pour chaque saison</h3>
<p>Au printemps, jean droit, t-shirt blanc et trench. En été, robe en coton et sandales plates. En automne, pull fin, jean brut et bottines. En hiver, col roulé, pantalon en laine et manteau chaud. Ces quatre formules couvrent l’essentiel des week-ends ; il suffit ensuite de varier les couleurs et les accessoires selon l’humeur.</p>""",
     faq=[("Comment avoir l’air décontracté mais stylé ?", "Misez sur des pièces de base à votre taille, deux couleurs neutres et une couleur d’accent, et une pièce qui structure la tenue comme une veste ou une ceinture."),
          ("Que porter pour un brunch ?", "Une blouse ou un top imprimé avec un jean droit ou une jupe midi, et des sandales ou des baskets propres."),
          ("Quels basiques avoir pour le week-end ?", "Un bon jean, des t-shirts unis, une chemise ou surchemise, une maille, une veste légère et une paire de baskets unies.")],
     related=["tops-tshirts", "pants-jeans", "city-vacation"]),

dict(key="how-virtual-try-on-works", kind="k3", lang="fr", path="/fr/guides/comment-fonctionne-essayage-virtuel/",
     title="Comment fonctionne l’essayage virtuel de vêtements ?",
     desc="L’essayage virtuel de vêtements expliqué simplement : ce que fait l’IA, de quelle photo elle a besoin, ce qu’elle montre bien, ses limites, et les étapes dans l’app.",
     h1="Comment fonctionne l’essayage virtuel de vêtements ?",
     intro="L’essayage virtuel génère une image de vous portant un vêtement que vous n’avez jamais enfilé. Voici ce qui se passe entre votre photo et le résultat, et comment en tirer des aperçus fiables.",
     img="screen-3",
     body="""<h2>Le principe</h2>
<p>Une application d’essayage virtuel part de deux images : une photo de vous et une photo du vêtement. Un modèle d’intelligence artificielle analyse votre corps, votre pose et ce que vous portez, puis analyse la forme, la couleur, la matière et les motifs du vêtement. Il génère ensuite une nouvelle image où le vêtement remplace votre tenue, en conservant votre visage, votre posture et l’arrière-plan.</p>
<p>Ce n’est pas un simple collage : le vêtement est redessiné pour suivre vos épaules, votre taille et la position de vos bras, avec des plis et des ombres cohérents.</p>
<h2>Les étapes dans Fashion Try On</h2>
<ol>
<li><b>Upload Your Photo</b> : importez une photo de vous en pied.</li>
<li><b>Choose Clothing</b> : « Upload » pour importer la photo d’un vêtement repéré en ligne, ou « Browse » pour parcourir la collection intégrée (Shirts, Dresses, Jackets, Pants…).</li>
<li><b>Select Gender</b> : None, Female ou Male, pour que la coupe soit placée correctement.</li>
<li><b>Try On Outfit</b> : le résultat s’affiche (« Your Virtual Try-On Result »). Vous pouvez l’enregistrer dans Photos, le partager, essayer une autre tenue ou retrouver vos essais dans l’historique.</li>
</ol>
<p>La version gratuite comprend un essayage ; des achats intégrés permettent d’en faire davantage.</p>
<h2>Ce que l’essayage montre bien</h2>
<ul>
<li><b>Le style</b> : la coupe vous plaît-elle sur vous, et pas seulement sur le mannequin ?</li>
<li><b>La couleur</b> : s’accorde-t-elle à votre teint, à vos cheveux ?</li>
<li><b>Les proportions générales</b> : longueur approximative, volume, effet sur la silhouette.</li>
<li><b>L’ensemble</b> : le nouveau haut va-t-il avec le pantalon que vous portez sur la photo ?</li>
</ul>
<h2>Ses limites</h2>
<ol class="checks">
<li><b>La taille</b> : l’IA ne connaît pas les mesures du vêtement. Elle montre l’allure, pas l’ajustement d’un 38 ou d’un 40.</li>
<li><b>La matière</b> : elle ne dit rien du toucher, de l’épaisseur ou de la chaleur.</li>
<li><b>Les détails cachés</b> : un dos nu ou une fente invisibles sur la photo produit ne seront pas devinés.</li>
<li><b>La qualité des images</b> : une photo floue ou un vêtement partiellement masqué donnent des résultats moins crédibles.</li>
</ol>
<h2>Comment obtenir les meilleurs résultats</h2>
<h3>Votre photo</h3>
<p>En pied, debout, de face, les bras légèrement écartés, sous une lumière homogène, devant un fond dégagé, en vêtements près du corps et sans filtre. Notre check-list photo vérifie ces points en six questions.</p>
<h3>La photo du vêtement</h3>
<p>Choisissez l’image principale de la fiche produit : vêtement entier, de face, sur fond uni ou porté par un mannequin. Évitez les montages, les textes et les photos de détail.</p>
<h2>Confidentialité et respect</h2>
<p>N’importez que des photos de vous, ou d’adultes qui ont donné leur accord. L’essayage virtuel est un outil d’aide à l’achat, pas un moyen de modifier l’image d’autrui.</p>
<p>Le résultat reste un aperçu : utilisez-le pour trier et comparer, puis vérifiez la taille et la matière avant d’acheter.</p>""",
     faq=[("Comment marche l’essayage virtuel de vêtements ?", "Vous importez une photo de vous et une photo du vêtement ; une IA génère une image de vous portant ce vêtement, en gardant votre visage, votre pose et l’arrière-plan."),
          ("L’essayage virtuel est-il fiable pour la taille ?", "Non. Il montre le style, la couleur et l’allure générale. Pour la taille, prenez vos mesures et comparez avec le guide de la marque."),
          ("Quelle photo utiliser pour l’essayage virtuel ?", "Une photo nette en pied, de face, bien éclairée, en vêtements ajustés, devant un fond dégagé et sans autre personne."),
          ("Peut-on essayer des vêtements de n’importe quel site ?", "Oui, si vous enregistrez la photo produit et l’importez dans l’app. Les photos nettes du vêtement entier vu de face donnent les meilleurs résultats.")],
     related=["shop-online-smarter", "mens-virtual-try-on", "dresses"]),

dict(key="shop-online-smarter", kind="k3", lang="fr", path="/fr/guides/acheter-vetements-en-ligne/",
     title="Acheter des vêtements en ligne : conseils pour moins de retours",
     desc="Comment acheter des vêtements en ligne sans se tromper : lire une fiche produit, guide des tailles, avis, matières, essayage virtuel et politique de retour.",
     h1="Acheter des vêtements en ligne sans se tromper",
     intro="Commander des vêtements en ligne est pratique, mais les retours sont fastidieux et pas toujours gratuits. Quelques réflexes avant de valider le panier évitent la plupart des mauvaises surprises.",
     img="ex2-result",
     body="""<h2>1. Lire la fiche produit en entier</h2>
<p>La photo attire, mais le texte renseigne. Cherchez la <b>composition</b> (coton, laine, viscose, polyester), la <b>coupe</b> (ajustée, regular, oversize), les <b>mesures du vêtement</b> (longueur, largeur à plat) et la <b>taille portée par le mannequin</b> avec sa hauteur. Si le mannequin mesure 1,78 m et porte un S, une robe midi sera probablement plus longue sur vous si vous êtes plus petite.</p>
<h2>2. Mesurer plutôt que deviner</h2>
<p>Une taille 38 n’a pas la même définition d’une marque à l’autre. Prenez vos mensurations (poitrine, taille, hanches, entrejambe) et comparez-les au guide des tailles de la marque, pas à votre taille habituelle. Encore mieux : mesurez à plat un vêtement que vous aimez porter et comparez avec les mesures du produit.</p>
<h2>3. Lire les avis intelligemment</h2>
<ul>
<li>Cherchez les mentions « taille petit », « taille grand », « transparent », « froisse ».</li>
<li>Privilégiez les avis qui indiquent la taille et la morphologie de la personne.</li>
<li>Méfiez-vous des avis uniquement enthousiastes sans aucun détail.</li>
</ul>
<h2>4. Vérifier le style avant la taille</h2>
<p>Beaucoup de retours ne viennent pas d’une mauvaise taille, mais d’un vêtement qui « ne va pas » : la couleur éteint le teint, la coupe ne flatte pas, l’ensemble ne ressemble pas à la photo. L’essayage virtuel répond à cette question avant l’achat. Avec Fashion Try On, enregistrez la photo du produit, importez-la avec votre photo en pied, et voyez le vêtement sur vous. Si le résultat ne vous convainc pas, vous économisez une commande et un retour.</p>
<h2>5. La check-list avant de payer</h2>
<ol class="checks">
<li><b>J’ai vu le vêtement sur moi</b> ou je peux l’imaginer avec une pièce similaire que je possède.</li>
<li><b>J’ai comparé mes mesures</b> avec le guide de la marque.</li>
<li><b>Je sais avec quoi je vais le porter</b> : au moins trois pièces de ma garde-robe.</li>
<li><b>J’ai lu la politique de retour</b> : délai, frais, retour en magasin possible ou non.</li>
<li><b>Je n’achète pas deux tailles par réflexe</b>, sauf si je suis sûr de renvoyer l’une des deux rapidement.</li>
</ol>
<h2>6. Comprendre les politiques de retour</h2>
<p>En France et dans l’Union européenne, l’achat à distance ouvre en général un droit de rétractation de 14 jours, mais les frais de retour peuvent rester à votre charge selon le vendeur. En Suisse et au Québec, les règles diffèrent et dépendent surtout des conditions du commerçant. Lisez toujours la page « Retours » avant de commander, en particulier pour les vendeurs hors de votre pays.</p>
<h3>Les achats à l’étranger</h3>
<p>Sur un site britannique ou américain, les tailles changent (un 40 français correspond généralement à un UK 12 ou un US 8), et des droits de douane peuvent s’ajouter hors de l’Union européenne. Notre convertisseur de tailles donne les équivalences courantes.</p>
<h2>7. Après réception</h2>
<ul>
<li>Essayez le vêtement rapidement, avec les étiquettes, pour rester dans les délais.</li>
<li>Essayez-le avec les chaussures et les pièces prévues, à la lumière du jour.</li>
<li>Notez ce qui ne va pas : cela vous aidera pour la prochaine commande dans la même marque.</li>
</ul>""",
     faq=[("Comment éviter les retours quand on achète des vêtements en ligne ?", "Comparez vos mensurations au guide de la marque, lisez la composition et les avis, et vérifiez le style sur vous avec un essayage virtuel avant de commander."),
          ("Comment savoir si un vêtement me va avant de l’acheter en ligne ?", "Pour le style et la couleur, essayez-le virtuellement sur votre photo. Pour la taille, comparez vos mesures et celles d’un vêtement similaire que vous possédez."),
          ("Quel est le délai de retour pour un achat en ligne ?", "Dans l’Union européenne, le droit de rétractation est en général de 14 jours pour un achat à distance. Les frais et modalités dépendent du vendeur : lisez ses conditions.")],
     related=["how-to-measure-yourself", "how-virtual-try-on-works", "dresses"]),

dict(key="how-to-measure-yourself", kind="k3", lang="fr", path="/fr/guides/prendre-ses-mensurations/",
     title="Prendre ses mensurations : le guide pour bien choisir sa taille",
     desc="Comment prendre ses mensurations seul : tour de poitrine, taille, hanches, entrejambe, encolure, épaules. Les bons gestes et comment les comparer aux guides.",
     h1="Comment prendre ses mensurations pour acheter en ligne",
     intro="Vos mensurations sont le seul repère fiable d’une marque à l’autre. Il suffit d’un mètre ruban et de dix minutes pour les relever une bonne fois pour toutes.",
     img="ex3-result",
     body="""<h2>Le matériel et les bons gestes</h2>
<ul>
<li>Un <b>mètre ruban souple</b> de couturière. À défaut, une ficelle que vous mesurez ensuite avec une règle.</li>
<li>Des sous-vêtements ou des vêtements fins, sans ceinture ni poches remplies.</li>
<li>Un miroir pour vérifier que le ruban reste bien horizontal.</li>
<li>Le ruban doit être <b>ajusté sans serrer</b> : vous devez pouvoir glisser un doigt dessous.</li>
<li>Respirez normalement, sans rentrer le ventre.</li>
</ul>
<h2>Les mesures essentielles</h2>
<div class="table-scroll"><table>
<tr><th>Mesure</th><th>Où placer le ruban</th><th>Sert pour</th></tr>
<tr><td>Tour de poitrine</td><td>À l’endroit le plus fort de la poitrine, sous les bras</td><td>Hauts, robes, vestes</td></tr>
<tr><td>Tour de taille</td><td>Au creux de la taille, généralement au-dessus du nombril</td><td>Pantalons, jupes, robes</td></tr>
<tr><td>Tour de hanches</td><td>À l’endroit le plus fort des fesses, pieds joints</td><td>Pantalons, jupes, robes</td></tr>
<tr><td>Entrejambe</td><td>De l’entrejambe jusqu’au sol, à l’intérieur de la jambe</td><td>Longueur de pantalon</td></tr>
<tr><td>Encolure</td><td>Autour du cou, à la base, un doigt glissé dessous</td><td>Chemises homme</td></tr>
<tr><td>Largeur d’épaules</td><td>D’une pointe d’épaule à l’autre, dans le dos</td><td>Vestes, costumes</td></tr>
<tr><td>Longueur de bras</td><td>De la pointe de l’épaule au poignet, bras légèrement plié</td><td>Manches</td></tr>
</table></div>
<h2>Mesurer seul : astuces</h2>
<ol class="checks">
<li><b>Le tour de poitrine</b> : placez le ruban devant le miroir et vérifiez qu’il ne descend pas dans le dos.</li>
<li><b>L’entrejambe</b> : mesurez plutôt un pantalon qui vous va bien, de la couture d’entrejambe à l’ourlet.</li>
<li><b>Les épaules</b> : mesurez une veste ou une chemise bien ajustée, posée à plat.</li>
<li><b>Notez tout</b> avec la date, dans les notes de votre téléphone : vous les aurez sous la main au moment de commander.</li>
</ol>
<h2>Comparer avec le guide des tailles</h2>
<p>Chaque marque publie un guide qui associe des mensurations à ses tailles. Si vous êtes entre deux tailles, regardez la coupe : pour une pièce ajustée, prenez la taille au-dessus ; pour une pièce oversize, celle en dessous peut suffire. Pour un pantalon, c’est souvent le tour de hanches qui décide ; pour une veste, le tour de poitrine et les épaules.</p>
<h3>Mensurations du corps ou mesures du vêtement ?</h3>
<p>Ne confondez pas les deux. Le guide des tailles indique vos mensurations ; la fiche produit donne parfois les mesures du vêtement lui-même, qui incluent l’aisance. Un pull de 55 cm de large à plat fait 110 cm de tour : comparez avec un pull que vous possédez.</p>
<h2>La taille et le style, deux questions séparées</h2>
<p>Les mensurations disent si un vêtement vous ira en taille, pas s’il vous ira en style. Pour la coupe et la couleur, un essayage virtuel complète utilement vos mesures. Dans Fashion Try On, importez votre photo et la photo du vêtement repéré : si le style vous plaît, il ne reste qu’à choisir la taille avec vos mesures.</p>
<h2>Quand les reprendre ?</h2>
<p>Reprenez vos mesures tous les six mois environ, ou après un changement de poids, une grossesse ou une reprise du sport. Le corps évolue, et la taille notée l’an dernier n’est peut-être plus la bonne.</p>""",
     faq=[("Comment prendre son tour de hanches ?", "Pieds joints, passez le ruban autour de l’endroit le plus fort des fesses, bien à l’horizontale, ajusté sans serrer."),
          ("Où se mesure le tour de taille ?", "Au creux naturel de la taille, la partie la plus fine du buste, généralement un peu au-dessus du nombril."),
          ("Comment mesurer son entrejambe seul ?", "Le plus simple est de mesurer un pantalon qui vous va bien, de la couture d’entrejambe jusqu’à l’ourlet, le long de la couture intérieure."),
          ("Que faire si je suis entre deux tailles ?", "Regardez la coupe et la matière : prenez la taille au-dessus pour une pièce ajustée ou peu élastique, la taille en dessous pour une coupe ample.")],
     related=["shop-online-smarter", "pants-jeans", "suits-blazers"]),

dict(key="dress-silhouettes", kind="k3", lang="fr", path="/fr/guides/coupes-de-robes/",
     title="Coupes de robes : trapèze, portefeuille, fourreau, droite…",
     desc="Les principales coupes de robes expliquées : trapèze, portefeuille, fourreau, droite, patineuse, empire, chemise, nuisette. Effets, occasions et essayage.",
     h1="Les coupes de robes : le guide pour s’y retrouver",
     intro="Trapèze, portefeuille, fourreau, droite, patineuse : chaque coupe dessine une silhouette différente. Connaître leurs effets aide à cibler ses recherches et à choisir la robe adaptée à l’occasion.",
     img="ex1-result",
     body="""<h2>Les coupes principales</h2>
<h3>Robe trapèze (A-line)</h3>
<p>Ajustée en haut, elle s’évase progressivement depuis la taille ou la poitrine, comme la lettre A. Facile à porter, elle équilibre les hanches et convient à beaucoup d’occasions, du bureau au mariage.</p>
<h3>Robe portefeuille (wrap)</h3>
<p>Croisée devant et nouée à la taille, elle forme un décolleté en V et marque la taille. Elle met en valeur les silhouettes en sablier et s’ajuste facilement grâce au lien.</p>
<h3>Robe fourreau (sheath)</h3>
<p>Ajustée de la poitrine aux genoux, elle suit le corps sans le mouler. Élégante et sobre, c’est une coupe classique pour le bureau, les cocktails et les cérémonies.</p>
<h3>Robe droite (shift)</h3>
<p>Sans marquage de taille, elle tombe droit depuis les épaules. Confortable et graphique, elle évoque les années 1960 et se porte bien courte ou au genou.</p>
<h3>Robe patineuse (fit-and-flare)</h3>
<p>Buste ajusté et jupe très évasée à partir de la taille. Elle crée du mouvement et marque la taille ; elle est souvent courte ou au genou.</p>
<h3>Robe empire</h3>
<p>La taille est placée juste sous la poitrine, puis la jupe tombe librement. Elle allonge la silhouette et laisse le ventre libre.</p>
<h3>Robe chemise, nuisette, sirène</h3>
<p>La <b>robe chemise</b> reprend le col et le boutonnage d’une chemise ; la <b>robe nuisette</b> est une robe fluide à fines bretelles, souvent en satin ; la <b>robe sirène</b> moule jusqu’aux genoux puis s’évase, surtout en tenue de soirée.</p>
<h2>Tableau récapitulatif</h2>
<div class="table-scroll"><table>
<tr><th>Coupe</th><th>Taille</th><th>Effet</th><th>Occasions</th></tr>
<tr><td>Trapèze</td><td>Marquée ou haute</td><td>Équilibre les hanches</td><td>Bureau, mariage, quotidien</td></tr>
<tr><td>Portefeuille</td><td>Marquée, nouée</td><td>Souligne la taille, décolleté V</td><td>Bureau, rendez-vous</td></tr>
<tr><td>Fourreau</td><td>Ajustée</td><td>Silhouette nette</td><td>Bureau, cocktail</td></tr>
<tr><td>Droite</td><td>Aucune</td><td>Graphique, confortable</td><td>Quotidien, soirée</td></tr>
<tr><td>Patineuse</td><td>Marquée</td><td>Volume en bas, mouvement</td><td>Fête, rendez-vous</td></tr>
<tr><td>Empire</td><td>Sous la poitrine</td><td>Allonge, ventre libre</td><td>Été, mariage</td></tr>
<tr><td>Sirène</td><td>Ajustée</td><td>Spectaculaire</td><td>Soirée, gala</td></tr>
</table></div>
<h2>Choisir sa coupe</h2>
<ol class="checks">
<li><b>Où voulez-vous attirer l’œil ?</b> La taille (portefeuille, patineuse), les jambes (droite courte), le décolleté (empire, portefeuille).</li>
<li><b>Quel confort recherchez-vous ?</b> Une robe droite ou empire laisse plus de liberté qu’un fourreau.</li>
<li><b>Quelle occasion ?</b> Fourreau et trapèze passent partout ; sirène et nuisette sont plus marquées.</li>
<li><b>Quelle matière ?</b> Une même coupe change d’allure entre un jersey fluide et un crêpe structuré.</li>
</ol>
<h2>Essayer plusieurs coupes sur sa photo</h2>
<p>Les conseils par morphologie ne remplacent pas un essai. Le plus simple est de comparer plusieurs coupes sur votre propre silhouette : importez votre photo en pied dans Fashion Try On, puis successivement une robe portefeuille, une robe trapèze et une robe droite repérées en ligne. Le résultat montre rapidement quelle forme vous convient le mieux, et vous pourrez ensuite cibler vos recherches avec le bon mot-clé.</p>
<h3>Les volants</h3>
<p>Une robe à volants superposés, comme la robe rouge de notre exemple, est souvent une variante de la coupe trapèze : ajustée en haut, elle prend du volume étage par étage. Elle donne du mouvement et convient bien aux occasions d’été.</p>""",
     faq=[("Quelle est la différence entre une robe trapèze et une robe patineuse ?", "La robe trapèze s’évase progressivement depuis la taille ; la robe patineuse a une jupe beaucoup plus ample qui part nettement de la taille marquée."),
          ("Quelle coupe de robe pour marquer la taille ?", "La robe portefeuille, la robe patineuse et la robe fourreau soulignent la taille. La robe droite, au contraire, ne la marque pas."),
          ("Quelle robe porter si l’on n’aime pas marquer la taille ?", "La robe droite et la robe empire laissent le ventre libre ; une robe chemise portée sans ceinture fonctionne aussi."),
          ("Comment savoir quelle coupe de robe me va ?", "Comparez plusieurs coupes sur votre photo en pied grâce à un essayage virtuel, puis essayez en magasin ou commandez la coupe qui vous convainc.")],
     related=["dresses", "wedding-guest", "skirts"]),

dict(key="mens-virtual-try-on", kind="k3", lang="fr", path="/fr/guides/essayage-virtuel-homme/",
     title="Essayage virtuel homme : chemises, vestes et costumes",
     desc="L’essayage virtuel pour homme : essayer chemises, vestes, pantalons et costumes sur votre photo, choisir le réglage Male, et les bons réflexes pour acheter en ligne.",
     h1="Essayage virtuel pour homme : mode d’emploi",
     intro="L’essayage virtuel n’est pas réservé aux robes. Pour une chemise, une veste ou un costume, voir la couleur et la coupe sur vous avant de commander évite bien des hésitations.",
     img="screen-3",
     body="""<h2>Pourquoi l’essayage virtuel est utile aux hommes</h2>
<p>Beaucoup d’hommes achètent toujours les mêmes coupes et les mêmes couleurs, faute de pouvoir essayer facilement autre chose. Une chemise rose, un blazer vert bouteille ou un pantalon large paraissent risqués sur une fiche produit. Les voir sur sa propre photo permet de sortir de ses habitudes sans multiplier les commandes et les retours.</p>
<h2>Les étapes dans Fashion Try On</h2>
<ol>
<li><b>Votre photo</b> : en pied, debout, de face, les bras légèrement écartés, dans un t-shirt et un pantalon près du corps.</li>
<li><b>Le vêtement</b> : importez la photo produit avec « Upload », ou parcourez la collection intégrée. La catégorie Shirts propose par exemple Black Formal Shirt, Striped Button-Up ou Checkered Shirt.</li>
<li><b>Le genre</b> : sélectionnez Male à l’étape Select Gender, pour que la coupe soit adaptée à une silhouette masculine.</li>
<li><b>Le résultat</b> : touchez Try On Outfit, puis enregistrez, partagez ou essayez une autre pièce.</li>
</ol>
<h2>Quelles pièces essayer ?</h2>
<div class="table-scroll"><table>
<tr><th>Pièce</th><th>Ce que l’essayage montre</th><th>À vérifier ailleurs</th></tr>
<tr><td>Chemise</td><td>Couleur, motif, col</td><td>Encolure, longueur de manche</td></tr>
<tr><td>Blazer, veste</td><td>Couleur, longueur, revers</td><td>Tour de poitrine, épaules</td></tr>
<tr><td>Costume</td><td>Allure générale, teinte</td><td>Taille de veste et de pantalon</td></tr>
<tr><td>Pantalon, jean</td><td>Coupe, largeur, couleur</td><td>Tour de taille, entrejambe</td></tr>
<tr><td>Manteau</td><td>Longueur, volume</td><td>Aisance sur un pull</td></tr>
<tr><td>Pull, maille</td><td>Encolure, couleur</td><td>Largeur à plat</td></tr>
</table></div>
<h2>Les réflexes pour un résultat crédible</h2>
<ol class="checks">
<li><b>Une photo sans veste épaisse</b> : l’IA doit voir vos épaules et votre buste.</li>
<li><b>Une photo produit portée</b> : une chemise sur un mannequin donne un meilleur rendu qu’une chemise pliée.</li>
<li><b>Une pièce à la fois</b> : essayez la veste, puis la chemise, plutôt qu’une photo de tenue complète chargée.</li>
<li><b>La bonne lumière</b> : une lumière homogène rend les couleurs fidèles, surtout pour le marine, le gris et le noir.</li>
</ol>
<h2>Les tailles homme à connaître</h2>
<p>L’essayage montre le style, pas la taille. Pour les chemises, la taille européenne correspond à l’encolure en centimètres (39, 40, 41…). Pour les vestes de costume, un 40 américain ou britannique correspond généralement à un 50 européen. Pour les jeans, W indique le tour de taille en pouces et L la longueur d’entrejambe. Notre convertisseur de tailles et notre guide des mensurations vous aident à choisir.</p>
<h3>Occasions fréquentes</h3>
<p>Mariage, entretien d’embauche, premier rendez-vous ou nouveau poste en business casual : ce sont les moments où l’on achète une pièce qu’on ne porte pas d’habitude. C’est là que l’essayage virtuel est le plus utile : comparer un costume bleu clair et un costume gris pour un mariage de jour, ou une chemise Oxford et une maille fine pour le bureau.</p>
<h2>À garder en tête</h2>
<ul>
<li>Le résultat est un aperçu généré par IA : il donne une bonne idée de l’allure, pas une garantie.</li>
<li>N’importez que des photos de vous, ou d’adultes qui ont donné leur accord.</li>
</ul>""",
     faq=[("L’essayage virtuel fonctionne-t-il pour les hommes ?", "Oui. Importez une photo de vous en pied et la photo du vêtement, puis choisissez Male à l’étape du genre pour que la coupe soit adaptée."),
          ("Peut-on essayer un costume virtuellement ?", "Oui. Choisissez une photo produit où le costume est porté de face par un mannequin. Le résultat montre la teinte, la longueur de veste et l’allure générale."),
          ("Comment connaître sa taille de chemise homme ?", "Mesurez votre tour de cou à la base, un doigt glissé sous le ruban : en Europe, la taille de chemise correspond à cette mesure en centimètres.")],
     related=["suits-blazers", "job-interview", "how-virtual-try-on-works"]),
]

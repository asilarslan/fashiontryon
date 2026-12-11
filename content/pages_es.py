# Páginas de contenido en español para fashiontryon.app (ver PAGES_SPEC.md).
# Solo datos reales de la app; sin precios, valoraciones, cifras de usuarios ni predicción de tallas.

PAGES = [
dict(key="dresses", kind="k1", lang="es", path="/es/probar/vestidos/",
     title="Probador virtual de vestidos: mira cómo te queda antes de comprar",
     desc="Cómo probarte vestidos online con IA: qué foto subir, qué largo, escote y color revisar y cómo comparar varios modelos antes de comprar un vestido online.",
     h1="Probador virtual de vestidos",
     intro="Un vestido es la prenda que más cambia según el cuerpo que lo lleva, y la foto de la tienda casi nunca te lo enseña. Así puedes ver el corte, el largo y el color sobre ti antes de pagar.",
     img="ex1-result",
     body="""<h2>Por qué probar un vestido antes de comprarlo</h2>
<p>En la foto del producto, el vestido lo lleva una modelo con una altura, una postura y una luz concretas. En ti, el mismo largo midi puede quedar por debajo de la rodilla o a media pantorrilla, el escote puede parecer más profundo y un estampado grande puede dominar todo el look. Ver la prenda sobre tu propia foto te ayuda a descartar rápido lo que no te convence.</p>
<h2>Cómo probarte un vestido con la app</h2>
<ol>
<li><b>Sube tu foto</b> de cuerpo entero, de pie y de frente, con ropa ajustada (unos vaqueros y una camiseta van bien).</li>
<li><b>Elige el vestido:</b> en Fashion Try On puedes ir a <b>Browse</b> y abrir la categoría Dresses, o pulsar <b>Upload</b> y subir la foto del vestido que has visto en una tienda online.</li>
<li><b>Selecciona Female</b> (o None) y pulsa <b>Try On Outfit</b>. Si dudas entre dos modelos, usa <b>Try Another Outfit</b> sobre la misma foto y compáralos en <b>View History</b>.</li>
</ol>
<h2>Qué mirar en el resultado</h2>
<ol class="checks">
<li><b>Largo:</b> fíjate en dónde cae el bajo respecto a la rodilla y el tobillo. Un largo que corta la pierna en su punto más ancho suele acortar la figura.</li>
<li><b>Cintura:</b> comprueba si la costura de la cintura cae en tu cintura natural o más arriba. Eso cambia mucho la proporción entre torso y piernas.</li>
<li><b>Escote y mangas:</b> un escote en V alarga el cuello; las mangas abullonadas o con volante añaden volumen arriba.</li>
<li><b>Color junto a tu cara:</b> mira si el tono ilumina tu piel o la apaga. Es lo que más se nota en las fotos del evento.</li>
<li><b>Estampado:</b> los estampados pequeños se leen como textura; los grandes, como protagonistas.</li>
</ol>
<h2>Elegir la foto del vestido</h2>
<p>La imagen de la prenda importa tanto como la tuya. Usa la foto principal del producto, de frente y con el vestido entero a la vista. Evita las fotos de detalle, las que tienen el vestido doblado y los collages con varias prendas. Si la tienda muestra el vestido sobre un fondo blanco, suele dar un resultado más limpio.</p>
<h2>Tipos de vestido y para quién funcionan</h2>
<ul>
<li><b>Vestido cruzado (wrap):</b> marca la cintura y se adapta a muchas siluetas; ideal para oficina e invitada de día.</li>
<li><b>Vestido camisero:</b> cómodo, con botones; queda mejor con cinturón si quieres definir la cintura.</li>
<li><b>Vestido lápiz o tubo:</b> sigue la línea del cuerpo; elegante para eventos formales.</li>
<li><b>Vestido de volantes o escalonado:</b> mucho movimiento y aire veraniego, como el vestido rojo del ejemplo.</li>
</ul>
<p>Si quieres conocer mejor cada corte, consulta nuestra guía de tipos de vestidos.</p>
<h2>Lo que el probador no te dice</h2>
<p>La prueba virtual muestra estilo y color, no si una talla concreta te va a quedar bien. Para eso, mídete el pecho, la cintura y la cadera y compáralos con la guía de tallas de la tienda. Lee también la composición: un vestido de punto con elastán perdona más que uno de lino o de satén sin elasticidad.</p>""",
     faq=[("¿Puedo probarme un vestido de cualquier tienda online?", "Sí. Guarda la foto principal del vestido y súbela con Upload en el paso 2 de la app. Las fotos de frente y con fondo liso funcionan mejor."),
          ("¿El probador virtual me dice qué talla de vestido pedir?", "No. Muestra cómo te quedan el corte, el largo y el color. Para la talla, tómate medidas y consulta la guía de tallas de la tienda."),
          ("¿Qué foto mía debo usar para probarme vestidos?", "Una foto de cuerpo entero, de pie, de frente, con buena luz y ropa ajustada, para que el vestido caiga de forma realista."),
          ("¿Puedo comparar varios vestidos?", "Sí. Usa Try Another Outfit sobre la misma foto y revisa todas las pruebas en View History.")],
     related=["dress-silhouettes", "wedding-guest", "skirts"]),

dict(key="shirts-blouses", kind="k1", lang="es", path="/es/probar/camisas-blusas/",
     title="Probador virtual de camisas y blusas: pruébatelas con IA",
     desc="Prueba camisas y blusas en tu propia foto: cuello, color, estampado y largo. Consejos para elegir blusa de seda, camisa de rayas o de cuadros antes de comprar.",
     h1="Probador virtual de camisas y blusas",
     intro="Una camisa se ve sobre todo de cintura para arriba, justo la zona que más sale en fotos y videollamadas. Pruébatela en tu foto y decide por el color y el cuello, no solo por la percha.",
     img="ex2-result",
     body="""<h2>Camisas y blusas: lo que cambia de la foto a ti</h2>
<p>Una blusa de seda blanca puede parecer luminosa en la tienda y apagada junto a tu tono de piel. Una camisa de rayas finas puede verse elegante en la modelo y demasiado cargada en un torso corto. Como la parte superior está cerca de la cara, el color y el estampado se notan más que en cualquier otra prenda.</p>
<h2>Cómo probarte una camisa o blusa</h2>
<ol>
<li>Sube una foto de cuerpo entero en la que se te vean bien los hombros y los brazos, sin bolso ni chaqueta.</li>
<li>En Fashion Try On abre <b>Browse</b> y la categoría <b>Shirts</b>: hay modelos como White Silk Blouse, Pink Satin Shirt, Floral Print Blouse, Striped Button-Up, Black Formal Shirt y Checkered Shirt. Si ya tienes una en el carrito, pulsa <b>Upload</b> y sube la foto del producto.</li>
<li>Elige Female, Male o None y pulsa <b>Try On Outfit</b>.</li>
</ol>
<h2>Qué revisar en el resultado</h2>
<ol class="checks">
<li><b>Cuello:</b> un cuello camisero clásico estructura la cara; un cuello redondo o con lazada suaviza.</li>
<li><b>Hombros:</b> mira si la costura del hombro queda en su sitio o cae. Las blusas de hombro caído tienen un aire más relajado.</li>
<li><b>Largo:</b> decide si la llevarás por dentro o por fuera. Una camisa larga por fuera puede acortar las piernas.</li>
<li><b>Brillo del tejido:</b> el satén y la seda reflejan la luz y añaden volumen visual; el algodón mate es más discreto.</li>
<li><b>Estampado a escala:</b> compara cómo se ve el tamaño del estampado en tu foto frente a la de la tienda.</li>
</ol>
<h2>Guía rápida por tipo</h2>
<div class="table-scroll"><table>
<tr><th>Tipo</th><th>Cuándo funciona</th><th>Ojo con</th></tr>
<tr><td>Blusa de seda o satén</td><td>Oficina, cenas, eventos de día</td><td>Marca más el cuerpo; elige bien el color</td></tr>
<tr><td>Camisa blanca de algodón</td><td>Casi todo: vaqueros, traje, falda</td><td>Las transparencias, mira la composición</td></tr>
<tr><td>Camisa de rayas</td><td>Look de oficina o fin de semana</td><td>Rayas anchas en horizontal ensanchan</td></tr>
<tr><td>Camisa de cuadros</td><td>Informal, entretiempo</td><td>Cuadros grandes cargan torsos pequeños</td></tr>
<tr><td>Blusa estampada</td><td>Primavera, vacaciones, citas</td><td>Combínala con prendas lisas</td></tr>
</table></div>
<h2>Consejos para la foto de la prenda</h2>
<p>Las tiendas suelen mostrar la camisa abotonada sobre un modelo o estirada en plano. Ambas sirven. Evita la foto de espaldas o de detalle del puño. Si la blusa tiene un lazo o un nudo, elige una imagen donde se vea completo para que el resultado lo refleje.</p>
<h2>Después de la prueba</h2>
<p>Si te gusta cómo queda, guarda el resultado con <b>Save to Photos</b> y compáralo con lo que ya tienes en el armario: ¿combina con tus pantalones o faldas? Recuerda que la prueba muestra el estilo; para la talla, mide el contorno de pecho y compáralo con la guía de la tienda, y fíjate en si el modelo es entallado o recto.</p>""",
     faq=[("¿Qué camisas puedo probar en la app?", "La colección incluye camisas y blusas como White Silk Blouse, Pink Satin Shirt, Floral Print Blouse, Striped Button-Up, Black Formal Shirt y Checkered Shirt. También puedes subir la foto de cualquier camisa."),
          ("¿Sirve para camisas de hombre?", "Sí. Selecciona Male en el paso 3 y sube la foto de la camisa que quieras probar."),
          ("¿Cómo sé si una blusa me favorece?", "Fíjate en el color junto a tu cara, el tipo de cuello y el largo. Pruébala en tu foto y compárala con otras opciones antes de decidir.")],
     related=["tops-tshirts", "business-casual", "job-interview"]),

dict(key="jackets-coats", kind="k1", lang="es", path="/es/probar/chaquetas-abrigos/",
     title="Probador virtual de chaquetas y abrigos: prueba antes de comprar",
     desc="Prueba chaquetas, cazadoras y abrigos sobre tu foto: largo, volumen, cuello y color. Qué revisar antes de comprar un abrigo online, la prenda más cara del armario.",
     h1="Probador virtual de chaquetas y abrigos",
     intro="Un abrigo es una compra para varios inviernos y suele ser de las prendas más caras del armario. Ver el largo y el volumen sobre ti te ayuda a elegir con calma.",
     img="screen-3",
     body="""<h2>Por qué las chaquetas engañan en la foto</h2>
<p>Las chaquetas y abrigos se fotografían abiertos, con las manos en los bolsillos o en movimiento. Así es difícil saber cuánto volumen añaden, dónde cae el largo o cómo se ve el cuello. Además, un abrigo cubre casi todo el look, así que su color es lo que más se verá durante meses.</p>
<h2>Cómo probarte una chaqueta en la app</h2>
<ol>
<li>Sube una foto de cuerpo entero con ropa fina y ajustada. No lleves ya un abrigo puesto: la IA trabaja mejor sobre una base sencilla.</li>
<li>En Fashion Try On abre <b>Browse</b> y la categoría <b>Jackets</b>, o pulsa <b>Upload</b> y sube la foto del abrigo que has visto online.</li>
<li>Selecciona Female, Male o None y pulsa <b>Try On Outfit</b>. Prueba el mismo abrigo en dos colores para comparar.</li>
</ol>
<h2>Qué revisar en el resultado</h2>
<ol class="checks">
<li><b>Largo:</b> una cazadora corta marca la cintura; un abrigo a la rodilla es más versátil; uno largo hasta el tobillo pide calzado con algo de presencia.</li>
<li><b>Hombros:</b> los hombros estructurados dan un aire formal; los caídos, más relajado y oversize.</li>
<li><b>Volumen:</b> mira si la prenda ensancha demasiado la silueta. Un cinturón o un corte entallado lo compensan.</li>
<li><b>Cuello y solapas:</b> las solapas anchas enmarcan la cara; un cuello alto o mao es más minimalista.</li>
<li><b>Color base:</b> camel, negro, gris y azul marino combinan con casi todo; un color fuerte se convierte en el centro del look.</li>
</ol>
<h2>Tipos más buscados</h2>
<ul>
<li><b>Cazadora vaquera:</b> básica de entretiempo; revisa el tono del lavado junto a tus pantalones.</li>
<li><b>Chaqueta de cuero o polipiel:</b> corte corto, encaja con vestidos y vaqueros.</li>
<li><b>Trench o gabardina:</b> clásico de primavera y otoño; el cinturón cambia mucho el resultado.</li>
<li><b>Abrigo de paño:</b> la prenda formal de invierno; el largo y el color son decisivos.</li>
<li><b>Plumífero o anorak:</b> mucho volumen; compara versiones cortas y largas.</li>
<li><b>Chaqueta corta tipo cropped:</b> como la rosa de nuestro ejemplo, va bien con faldas y vestidos de cintura alta.</li>
</ul>
<h2>La foto de la prenda</h2>
<p>Elige una imagen de frente con el abrigo cerrado o al menos con ambos lados visibles. Si la tienda solo tiene fotos de la modelo caminando, busca la foto en plano o la de fondo blanco. Evita imágenes con bufanda o bolso tapando la parte delantera.</p>
<h2>Antes de pagar</h2>
<p>La prueba virtual te enseña el estilo, no el ajuste. Para un abrigo, mide el contorno de pecho por encima del jersey más grueso que vayas a llevar debajo y revisa el largo en centímetros que indica la tienda. Comprueba también la composición: la lana aporta calor, el poliéster pesa menos pero abriga distinto.</p>
<h2>Combinar el abrigo con lo que ya tienes</h2>
<p>Antes de decidir, piensa en lo que llevarás debajo la mayoría de los días. Un abrigo largo y recto encaja sobre vestidos midi y pantalones anchos; una cazadora corta funciona mejor con vaqueros y faldas de tiro alto. Si tu armario es sobre todo de tonos fríos (gris, azul, negro), un abrigo camel aporta calidez; si es de tonos tierra, uno gris o azul marino da contraste.</p>""",
     faq=[("¿Puedo probarme un abrigo de cualquier tienda?", "Sí. Sube la foto del abrigo en el paso 2 con Upload. Funcionan mejor las fotos de frente, con la prenda completa a la vista."),
          ("¿Debo llevar chaqueta en mi foto?", "No. Usa ropa fina y ajustada para que la IA pueda colocar el abrigo de forma realista."),
          ("¿Cómo elijo el largo de un abrigo?", "Prueba varios largos sobre tu foto. Los abrigos a la rodilla son los más versátiles; los cortos marcan más la cintura."),
          ("¿Funciona con chaquetas de hombre?", "Sí. Selecciona Male en el paso 3 y sube la foto de la chaqueta o el abrigo.")],
     related=["suits-blazers", "knitwear", "city-vacation"]),

dict(key="pants-jeans", kind="k1", lang="es", path="/es/probar/pantalones-vaqueros/",
     title="Probador virtual de pantalones y vaqueros: prueba cortes con IA",
     desc="Prueba pantalones y vaqueros en tu foto: tiro, corte recto, pitillo, wide leg o culotte. Mira la proporción y el largo antes de comprar pantalones online.",
     h1="Probador virtual de pantalones y vaqueros",
     intro="Con los pantalones, el corte lo es todo: el mismo vaquero en versión pitillo o wide leg cambia por completo tu silueta. Pruébalos en tu foto y fíjate en la proporción.",
     img="screen-3",
     body="""<h2>Lo difícil de comprar pantalones online</h2>
<p>Los pantalones son de las prendas con más devoluciones porque dependen de la altura, el tiro y la forma de la cadera. En la foto de la tienda, una modelo alta hace que cualquier largo parezca perfecto. En tu cuerpo, el bajo puede arrugarse sobre el zapato o quedarse corto. El probador virtual no mide, pero sí te enseña qué corte te equilibra.</p>
<h2>Cómo probarte pantalones</h2>
<ol>
<li>Sube una foto de cuerpo entero donde se te vean los pies y el calzado. Así podrás juzgar el largo.</li>
<li>En Fashion Try On abre <b>Browse</b> y la categoría <b>Pants</b>, o pulsa <b>Upload</b> y sube la foto del pantalón de la tienda.</li>
<li>Selecciona tu opción de género y pulsa <b>Try On Outfit</b>. Después prueba otro corte con <b>Try Another Outfit</b>.</li>
</ol>
<h2>Cortes de pantalón y qué aportan</h2>
<div class="table-scroll"><table>
<tr><th>Corte</th><th>Efecto</th><th>Combina con</th></tr>
<tr><td>Pitillo (skinny)</td><td>Ajustado de arriba abajo; define la pierna</td><td>Jerséis largos, blazers amplias</td></tr>
<tr><td>Recto</td><td>Neutro y fácil; el más versátil</td><td>Camisas, camisetas, americanas</td></tr>
<tr><td>Wide leg / palazzo</td><td>Alarga si es de tiro alto y llega al suelo</td><td>Tops ajustados, tacón o plataforma</td></tr>
<tr><td>Campana (flare)</td><td>Equilibra caderas y alarga</td><td>Blusas por dentro</td></tr>
<tr><td>Mom fit</td><td>Tiro alto, holgado en cadera, estrecho abajo</td><td>Camisetas metidas, zapatillas</td></tr>
<tr><td>Culotte</td><td>Ancho y por encima del tobillo</td><td>Zapato plano o sandalia</td></tr>
</table></div>
<h2>Qué revisar en el resultado</h2>
<ol class="checks">
<li><b>Tiro:</b> un tiro alto alarga las piernas; uno bajo alarga el torso.</li>
<li><b>Largo:</b> mira si el bajo toca el zapato, deja ver el tobillo o arrastra.</li>
<li><b>Volumen:</b> compara la anchura del pantalón con la de tu parte de arriba; si ambas son amplias, el look se pierde.</li>
<li><b>Lavado del vaquero:</b> un azul oscuro es más formal y estiliza; los lavados claros y desgastados son más informales.</li>
</ol>
<h2>La foto del pantalón</h2>
<p>Busca la foto de cuerpo entero de la modelo de frente o la imagen en plano con las dos perneras visibles. Las fotos cortadas a media pierna no dan información sobre el largo, así que evítalas.</p>
<h2>La talla, aparte</h2>
<p>Para acertar con la talla de un vaquero, mide tu cintura y tu cadera y compáralas con la guía de la tienda. Algunas marcas usan la talla en pulgadas de cintura (W) y largo (L); nuestro conversor de tallas te ayuda con la cintura. Revisa también si el tejido tiene elastán, porque cambia mucho cómo se ajusta.</p>
<h2>Combinar el pantalón con la parte de arriba</h2>
<p>La regla más útil es equilibrar volúmenes. Con un pantalón ancho, elige una parte de arriba ajustada o métela por dentro; con un pitillo, puedes permitirte un jersey amplio o una camisa oversize. Si quieres ver el conjunto completo, sube la foto de una modelo que lleve el pantalón con una camisa o camiseta parecida a la tuya. El calzado también cuenta: los pantalones anchos piden algo de plataforma o tacón, y los rectos admiten casi cualquier zapato, desde zapatillas blancas hasta mocasines.</p>""",
     faq=[("¿Puedo ver si un pantalón me queda largo?", "Puedes ver dónde cae el largo en la imagen generada, pero no es una medida exacta. Comprueba el largo de pierna en centímetros en la guía de la tienda."),
          ("¿Qué corte de vaquero estiliza más?", "Los de tiro alto con pierna recta, campana o wide leg hasta el suelo suelen alargar la figura. Pruébalos en tu foto para comparar."),
          ("¿Funciona con pantalones de hombre?", "Sí. Selecciona Male en el paso 3 y sube la foto del pantalón que quieras probar.")],
     related=["tops-tshirts", "weekend-casual", "how-to-measure-yourself"]),

dict(key="skirts", kind="k1", lang="es", path="/es/probar/faldas/",
     title="Probador virtual de faldas: largo midi, mini y plisada con IA",
     desc="Prueba faldas en tu foto antes de comprar: minifalda, midi, plisada, lápiz o de vuelo. Cómo elegir el largo y combinarla con la parte de arriba adecuada.",
     h1="Probador virtual de faldas",
     intro="El largo de una falda cambia toda la proporción del cuerpo, y unos centímetros marcan la diferencia. Pruébala en tu foto y decide con la imagen delante.",
     img="ex1-result",
     body="""<h2>El largo, la gran duda</h2>
<p>Una falda midi puede ser preciosa a media pantorrilla y poco favorecedora si corta la pierna en su parte más ancha. Una mini que en la tienda parece discreta puede quedarte más corta si eres alta. Como el largo depende de tu estatura, ver la falda en tu propia foto es la forma más rápida de saber si encaja con tu idea.</p>
<h2>Cómo probarte una falda</h2>
<ol>
<li>Sube una foto de cuerpo entero con las piernas visibles y calzado puesto, ya que el zapato cambia mucho el efecto del largo.</li>
<li>En Fashion Try On pulsa <b>Upload</b> en el paso 2 y sube la foto de la falda de la tienda. Si quieres ver el conjunto completo, también puedes subir la foto de una modelo con falda y top.</li>
<li>Selecciona Female o None y pulsa <b>Try On Outfit</b>.</li>
</ol>
<h2>Tipos de falda</h2>
<ul>
<li><b>Minifalda:</b> por encima de la rodilla; equilibra con un top más cubierto o una chaqueta corta.</li>
<li><b>Falda lápiz:</b> recta y ajustada, a la rodilla; clásica de oficina.</li>
<li><b>Falda de vuelo o evasé:</b> se abre desde la cintura; favorece a casi todas las siluetas.</li>
<li><b>Falda plisada:</b> mucho movimiento; en midi es muy versátil, de día y de noche.</li>
<li><b>Falda de volantes o escalonada:</b> veraniega y romántica, con más volumen abajo.</li>
<li><b>Falda larga o maxi:</b> hasta el tobillo; pide cuerpo ajustado arriba para no perder la silueta.</li>
</ul>
<h2>Qué revisar en el resultado</h2>
<ol class="checks">
<li><b>Dónde cae el bajo:</b> justo encima o debajo de la rodilla y a media pantorrilla suelen ser los puntos que mejor estilizan.</li>
<li><b>Cintura:</b> una falda de tiro alto con la parte de arriba metida alarga la pierna.</li>
<li><b>Volumen:</b> si la falda es amplia, la parte de arriba debería ser más ceñida, y al revés.</li>
<li><b>Color y estampado:</b> una falda estampada con un top liso es la combinación más fácil.</li>
</ol>
<h2>Un ejemplo real</h2>
<p>En uno de nuestros ejemplos, una mujer con chaqueta corta rosa y falda se prueba un vestido rojo de volantes. El cambio muestra bien cómo pasar de dos piezas a una sola prenda modifica la proporción: la cintura se ve donde la marca el vestido y el largo cambia la percepción de la altura.</p>
<h2>Elegir la foto de la falda</h2>
<p>Usa la foto en la que la falda se vea entera, de la cintura al bajo. Las fotos de la modelo sentada o caminando con mucho movimiento pueden confundir el largo. Si la tienda ofrece una foto en plano sobre fondo blanco, es una buena opción.</p>
<h2>Antes de pedirla</h2>
<p>Revisa en la ficha el largo en centímetros y compáralo con una falda que ya tengas. Mide tu cintura y tu cadera para elegir la talla según la guía de la tienda; la prueba virtual te muestra el estilo, no el ajuste.</p>""",
     faq=[("¿Qué largo de falda me favorece?", "Depende de tu altura y del calzado. Pruébate varios largos en tu foto: muchas personas se ven más estilizadas con el bajo por encima de la rodilla o a media pantorrilla."),
          ("¿Puedo probarme una falda y un top juntos?", "Sí, si subes la foto de una modelo que lleva el conjunto completo. También puedes probar las prendas por separado y comparar."),
          ("¿Qué falda combina con todo?", "Una falda midi lisa en negro, beige o azul marino, plisada o de vuelo, combina con camisas, jerséis y camisetas.")],
     related=["dresses", "tops-tshirts", "party"]),

dict(key="knitwear", kind="k1", lang="es", path="/es/probar/jerseis-punto/",
     title="Probador virtual de jerséis y punto: cárdigan, cuello alto y más",
     desc="Prueba jerséis, cárdigans y prendas de punto en tu foto: grosor, cuello, largo y color. Cómo elegir el jersey oversize o ajustado que te favorece antes de comprar.",
     h1="Probador virtual de jerséis y prendas de punto",
     intro="El punto cambia de volumen según el grosor del hilo y el corte, y en la foto de la tienda casi siempre parece más fino de lo que es. Pruébatelo en tu foto y mira cómo cae.",
     img="ex3-result",
     body="""<h2>Por qué el punto es difícil de comprar online</h2>
<p>Un jersey grueso añade volumen en el torso y los brazos; uno fino se pega más al cuerpo. En la tienda, la modelo suele llevarlo con la manga recogida o metido por delante en el pantalón, lo que cambia mucho el efecto. Ver la prenda sobre tu silueta te ayuda a decidir si quieres un oversize o algo más ajustado.</p>
<h2>Cómo probarte un jersey</h2>
<ol>
<li>Sube una foto de cuerpo entero con una camiseta ajustada, no con otro jersey ni abrigo.</li>
<li>En Fashion Try On pulsa <b>Upload</b> en el paso 2 y sube la foto del jersey o cárdigan de la tienda.</li>
<li>Selecciona Female, Male o None y pulsa <b>Try On Outfit</b>. Prueba el mismo modelo en otro color para ver cuál te ilumina más la cara.</li>
</ol>
<h2>Tipos de prenda de punto</h2>
<ul>
<li><b>Jersey de cuello redondo:</b> el más fácil; deja ver el cuello de una camisa si lo combinas.</li>
<li><b>Jersey de cuello alto:</b> elegante y abrigado; acorta visualmente el cuello, así que funciona mejor en tejidos finos.</li>
<li><b>Cuello de pico:</b> alarga el cuello y estiliza el torso.</li>
<li><b>Cárdigan:</b> abierto o abotonado; ideal como capa de entretiempo.</li>
<li><b>Jersey oversize:</b> cómodo y actual; pide una parte de abajo más ajustada.</li>
<li><b>Top de punto fino:</b> como el top amarillo de nuestro ejemplo, funciona como alternativa a una blusa.</li>
</ul>
<h2>Qué revisar en el resultado</h2>
<ol class="checks">
<li><b>Largo:</b> un jersey que cae por la cadera puede acortar las piernas; prueba a imaginarlo metido por delante.</li>
<li><b>Volumen en brazos:</b> las mangas abullonadas o muy anchas añaden peso visual arriba.</li>
<li><b>Cuello:</b> mira cómo enmarca tu cara y si deja ver joyas o una camisa.</li>
<li><b>Textura:</b> los ochos y los canalés gruesos se ven más voluminosos; el punto liso, más pulido.</li>
<li><b>Color:</b> los tonos crudos, camel y gris son base; los colores intensos funcionan bien junto a la cara si te favorecen.</li>
</ol>
<h2>La foto del jersey</h2>
<p>Elige la imagen de frente con la prenda entera, sin manos en los bolsillos ni bufanda. Si el jersey solo aparece doblado, la IA tendrá menos información sobre el largo y la caída. Las fotos en plano bien estiradas suelen funcionar.</p>
<h2>Composición y talla</h2>
<p>La prueba virtual muestra el estilo, no el tacto ni el ajuste. Lee la composición: la lana merino es fina y cálida, el algodón es más fresco, y la mezcla con acrílico suele perder forma antes. Para la talla, mide el contorno de pecho y compara el ancho en plano que dan algunas tiendas con un jersey que ya te guste.</p>
<h2>Cómo combinar el punto</h2>
<p>Un jersey grueso queda equilibrado con una falda midi lisa o un pantalón recto; uno fino se puede llevar por dentro de un pantalón de vestir para la oficina. El cárdigan abierto sobre una camiseta y un vaquero es un look de fin de semana fácil, y abrochado y metido en una falda resulta más arreglado.</p>""",
     faq=[("¿Puedo ver si un jersey oversize me queda bien?", "Sí, puedes ver el volumen y el largo sobre tu foto. Para saber cuánto holgado quedará en tu talla, compara las medidas de la tienda con un jersey que ya tengas."),
          ("¿Qué jersey estiliza más?", "Los de cuello de pico y punto fino, de largo hasta la cadera o metidos por delante, suelen estilizar. Pruébalos en tu foto para comparar."),
          ("¿Funciona con jerséis de hombre?", "Sí. Selecciona Male en el paso 3 y sube la foto del jersey.")],
     related=["jackets-coats", "weekend-casual", "tops-tshirts"]),

dict(key="tops-tshirts", kind="k1", lang="es", path="/es/probar/camisetas-tops/",
     title="Probador virtual de camisetas y tops: prueba básicos con IA",
     desc="Prueba camisetas, tops, camisolas y crop tops en tu foto: escote, largo, tirantes y color. Cómo elegir los básicos que más te favorecen antes de comprarlos online.",
     h1="Probador virtual de camisetas y tops",
     intro="Los básicos parecen fáciles de comprar, pero el escote, el largo y el color cambian mucho de una camiseta a otra. Pruébatelos en tu foto y quédate con los que de verdad te sientan bien.",
     img="ex3-result",
     body="""<h2>Pequeños detalles, gran diferencia</h2>
<p>Una camiseta blanca de cuello redondo y otra de pico no se ven igual en ti, aunque en la tienda parezcan casi idénticas. Lo mismo pasa con el largo: un crop top que en la modelo deja ver la cintura puede quedarte más arriba o más abajo. Como compramos básicos a menudo y en varios colores, merece la pena probar antes el corte.</p>
<h2>Cómo probarte un top</h2>
<ol>
<li>Sube una foto de cuerpo entero con ropa ajustada. En nuestro ejemplo, una mujer con camisola amarilla se prueba un top de flores con manga abullonada.</li>
<li>En Fashion Try On pulsa <b>Upload</b> en el paso 2 y sube la foto del top o la camiseta de la tienda.</li>
<li>Selecciona tu opción de género y pulsa <b>Try On Outfit</b>. Guarda el resultado con <b>Save to Photos</b> si quieres compararlo con otros.</li>
</ol>
<h2>Tipos de top</h2>
<div class="table-scroll"><table>
<tr><th>Tipo</th><th>Qué aporta</th><th>Combínalo con</th></tr>
<tr><td>Camiseta de cuello redondo</td><td>Básica, sencilla</td><td>Vaqueros, faldas, americana</td></tr>
<tr><td>Camiseta de cuello de pico</td><td>Alarga el cuello</td><td>Pantalón recto, cárdigan</td></tr>
<tr><td>Camisola o top de tirantes</td><td>Fresca y ligera</td><td>Chaqueta o camisa abierta encima</td></tr>
<tr><td>Crop top</td><td>Marca la cintura</td><td>Tiro alto: vaquero, falda midi</td></tr>
<tr><td>Top de manga abullonada</td><td>Volumen y aire romántico</td><td>Parte de abajo sencilla</td></tr>
<tr><td>Body</td><td>Queda liso por dentro</td><td>Faldas y pantalones de tiro alto</td></tr>
</table></div>
<h2>Qué revisar en el resultado</h2>
<ol class="checks">
<li><b>Escote:</b> el pico y el barco abren la zona del cuello; el redondo alto la cierra.</li>
<li><b>Tirantes y mangas:</b> mira si los tirantes cubren los del sujetador y cómo queda el largo de la manga en el brazo.</li>
<li><b>Largo:</b> decide si lo llevarás por dentro, por fuera o anudado.</li>
<li><b>Color:</b> en un básico, el color es lo que más pesa. Prueba blanco roto, gris y negro para ver cuál te favorece.</li>
<li><b>Transparencia:</b> la prueba no la muestra con exactitud; revisa el gramaje o los comentarios de la tienda.</li>
</ol>
<h2>La foto del producto</h2>
<p>Las camisetas suelen fotografiarse en plano. Funciona bien si la prenda está bien estirada y se ven las mangas enteras. Si el top tiene detalles como lazos, fruncidos o botones, elige la foto en la que se aprecien de frente.</p>
<h2>Compra de básicos con cabeza</h2>
<p>Cuando encuentres un corte que te funciona, apunta la marca, el modelo y la talla, y compra los demás colores del mismo modelo. Para la talla, compara el ancho de pecho y el largo que da la tienda con una camiseta que ya te quede como quieres.</p>
<h2>Cómo combinar un top</h2>
<p>Los tops con volumen, como los de manga abullonada, piden una parte de abajo sencilla: un vaquero recto, un pantalón de pinzas o una falda lisa. Las camisetas lisas, en cambio, admiten casi todo y son la base para lucir una americana, una falda estampada o una chaqueta de color. Una camisola de satén puede pasar del día a la noche cambiando solo la capa de encima y los zapatos.</p>""",
     faq=[("¿Qué tipo de camiseta favorece más?", "Depende de tu cuerpo y de tu estilo. El cuello de pico alarga el cuello y el torso; el redondo es más neutro. Pruébalas en tu foto para compararlas."),
          ("¿Puedo probarme un crop top?", "Sí. Sube la foto del crop top en el paso 2. Para ver el efecto completo, usa una foto tuya con pantalón o falda de tiro alto."),
          ("¿Funciona con camisetas de hombre?", "Sí. Selecciona Male en el paso 3 y sube la foto de la camiseta.")],
     related=["shirts-blouses", "pants-jeans", "weekend-casual"]),

dict(key="suits-blazers", kind="k1", lang="es", path="/es/probar/trajes-americanas/",
     title="Probador virtual de trajes y americanas para hombre y mujer",
     desc="Prueba trajes, americanas y blazers en tu foto: solapas, botones, largo y color. Para hombre y mujer, antes de comprar un traje online para la oficina o un evento.",
     h1="Probador virtual de trajes y americanas",
     intro="Una americana define todo el look, y un traje es una compra que se piensa. Pruébatelos en tu foto para elegir el color, el largo y el tipo de solapa con seguridad.",
     img="screen-3",
     body="""<h2>Por qué probar un traje antes de comprarlo</h2>
<p>En una americana, los detalles mandan: una solapa ancha o estrecha, una botonadura simple o cruzada, un largo que tapa la cadera o se queda en la cintura. En la foto de la tienda todo parece sobrio y correcto, pero en ti el color puede endurecer las facciones o el cruzado puede ensanchar demasiado. La prueba virtual te deja ver esos matices antes de gastar.</p>
<h2>Cómo probarte una americana o un traje</h2>
<ol>
<li>Sube una foto de cuerpo entero, de frente, con camisa o camiseta ajustada y pantalón sencillo.</li>
<li>En Fashion Try On pulsa <b>Upload</b> en el paso 2 y sube la foto del traje o la americana. La categoría <b>Jackets</b> del catálogo también sirve para explorar ideas.</li>
<li>Selecciona <b>Male</b> o <b>Female</b> según el corte de la prenda y pulsa <b>Try On Outfit</b>.</li>
</ol>
<h2>Detalles que conviene comparar</h2>
<ol class="checks">
<li><b>Botonadura:</b> la americana de un botón o dos botones estiliza; la cruzada añade anchura y formalidad.</li>
<li><b>Solapas:</b> las de muesca son las más clásicas; las de pico, más formales; las estrechas dan un aire moderno.</li>
<li><b>Largo:</b> en hombre, la americana suele cubrir el trasero; en mujer, puede ser corta, a la cadera o larga tipo oversize.</li>
<li><b>Hombros:</b> mira si la hombrera es marcada o natural. Cambia mucho la percepción de la silueta.</li>
<li><b>Color:</b> azul marino y gris marengo son los más versátiles; el negro es más de noche; los tonos claros, de día y verano.</li>
</ol>
<h2>Para hombre</h2>
<p>Si compras tu primer traje, el azul marino liso es la opción más fácil de llevar en una boda, una entrevista o la oficina. Pruébalo con camisa blanca y con camisa azul claro para ver cuál te favorece. Para la talla, recuerda que en Europa la talla de traje suele ser la de pecho en pulgadas más 10 (una 40 es una 50); nuestro conversor te ayuda.</p>
<h2>Para mujer</h2>
<p>El traje de chaqueta y pantalón o falda se ha convertido en un básico de oficina y de invitada. Una americana oversize sobre vaqueros funciona en un look business casual, mientras que un traje de color, como el beige o el verde, puede sustituir a un vestido en una boda de día. Prueba la americana con el pantalón y también sola, sobre una camiseta.</p>
<h2>La foto de la prenda</h2>
<p>Usa la foto principal con la americana abotonada y vista de frente. Evita las fotos en las que la chaqueta está abierta de par en par o el modelo cruza los brazos, porque se pierde la forma de las solapas y los botones.</p>
<h2>El ajuste, en la sastrería</h2>
<p>La prueba muestra el estilo, no el ajuste de la talla. Un traje casi siempre necesita pequeños arreglos en el largo de manga y del pantalón; tenlo en cuenta al comparar precios y tiendas.</p>""",
     faq=[("¿Puedo probarme un traje de hombre en la app?", "Sí. Selecciona Male en el paso 3 y sube la foto del traje o la americana en el paso 2."),
          ("¿Qué color de traje es más versátil?", "El azul marino y el gris marengo sirven para bodas, entrevistas y oficina. Pruébalos en tu foto con distintas camisas."),
          ("¿Cómo convierto mi talla de traje a talla europea?", "En general, suma 10 a la talla de pecho en pulgadas de EE. UU. o Reino Unido: una 40 equivale a una 50 europea. Consulta siempre la guía de la marca."),
          ("¿El probador me dice si el traje me quedará bien de talla?", "No. Muestra el estilo y el color. Para la talla, mide pecho y cintura y compara con la guía de la tienda.")],
     related=["mens-virtual-try-on", "job-interview", "business-casual"]),

dict(key="wedding-guest", kind="k2", lang="es", path="/es/outfits/invitada-boda/",
     title="Outfit para boda invitada: ideas por horario y pruébalas en ti",
     desc="Ideas de outfit para ir de invitada a una boda de día, de tarde o de noche: largo, colores que evitar y complementos. Prueba el vestido en tu foto antes de comprar.",
     h1="Outfit para boda: ideas para invitadas e invitados",
     intro="Ir de invitada a una boda significa acertar con el horario, el lugar y el protocolo sin eclipsar a los novios. Aquí tienes cómo elegir el look y probártelo en tu foto antes de comprarlo.",
     img="ex1-result",
     body="""<h2>Primero, lee la invitación</h2>
<p>La hora y el lugar dicen más que cualquier tendencia. Una boda de mañana en el campo no pide lo mismo que una ceremonia de noche en un hotel. Si la invitación indica un código de vestimenta (cóctel, etiqueta, informal), síguelo; si no, guíate por el horario.</p>
<h2>Outfit según el horario</h2>
<div class="table-scroll"><table>
<tr><th>Boda</th><th>Qué funciona</th><th>Tejidos y colores</th></tr>
<tr><td>De día / mañana</td><td>Vestido midi, conjunto de falda y top, mono, traje de color</td><td>Algodón, crepé, gasa; tonos claros y estampados</td></tr>
<tr><td>De tarde</td><td>Vestido midi o largo fluido, traje sastre elegante</td><td>Satén, crepé; tonos medios</td></tr>
<tr><td>De noche</td><td>Vestido largo o de cóctel, traje oscuro</td><td>Satén, terciopelo, seda; tonos profundos</td></tr>
<tr><td>En la playa o el campo</td><td>Vestido fluido, sandalias o cuña</td><td>Lino, algodón; colores vivos</td></tr>
</table></div>
<h2>Lo que conviene evitar</h2>
<ol class="checks">
<li><b>El blanco y sus primos:</b> marfil, crudo y beige muy claro se reservan para la novia en la mayoría de bodas.</li>
<li><b>El negro total en bodas de día:</b> en muchos lugares se sigue viendo como poco festivo por la mañana.</li>
<li><b>Lo demasiado corto o transparente</b> si la ceremonia es religiosa; lleva un chal o una chaqueta para la iglesia.</li>
<li><b>Tacones finos en césped:</b> mejor tacón ancho, cuña o plano elegante.</li>
</ol>
<h2>Ideas concretas para invitada</h2>
<ul>
<li><b>Vestido midi de estampado floral</b> con sandalias de tacón medio, para una boda de día en primavera.</li>
<li><b>Vestido de volantes en un color vivo</b>, como el rojo del ejemplo, para una boda de verano al aire libre.</li>
<li><b>Vestido de satén liso</b> en verde, azul o burdeos para una boda de tarde-noche.</li>
<li><b>Traje de chaqueta y pantalón de color</b> con top de seda, si prefieres no llevar vestido.</li>
<li><b>Falda plisada midi y blusa</b>, una opción que luego podrás reutilizar por separado.</li>
</ul>
<h2>Para invitados</h2>
<p>Un traje azul marino o gris es la apuesta segura. En bodas de día y de verano, los tonos claros como el beige o el azul piedra quedan bien; de noche, mejor oscuros. Camisa blanca o azul claro, corbata o pajarita según el estilo de la boda, y zapatos de piel limpios.</p>
<h2>Pruébatelo antes de comprar</h2>
<p>Comprar un vestido de invitada online es cómodo, pero las fotos de producto no dicen cómo te quedará el color ni el largo. Guarda la foto de las dos o tres opciones que más te gustan, súbelas en el paso 2 de Fashion Try On con tu foto de cuerpo entero y compáralas una a una. Puedes compartir los resultados con <b>Share</b> para pedir opinión a quien también va a la boda.</p>
<h2>Últimos detalles</h2>
<p>Pide el vestido con margen por si necesitas cambiar de talla, revisa la guía de medidas de la tienda y prueba el conjunto completo con zapatos unos días antes. Un bolso pequeño, unos pendientes y una capa para la noche completan el look.</p>""",
     faq=[("¿Qué ponerse para una boda de día?", "Un vestido midi o un conjunto en tonos claros o estampados, en tejidos ligeros como el algodón o la gasa, con tacón medio o cuña."),
          ("¿Se puede ir de negro a una boda?", "En bodas de noche suele aceptarse si el look es festivo. En bodas de día muchos lo evitan; mejor elige colores."),
          ("¿Qué colores no debe llevar una invitada?", "El blanco, el marfil y los crudos muy claros, que se reservan para la novia. Evita también el color del cortejo si te lo indican."),
          ("¿Puedo probarme un vestido de invitada antes de comprarlo online?", "Sí. Sube la foto del vestido en el paso 2 de la app junto a tu foto de cuerpo entero y verás cómo te quedan el estilo y el color.")],
     related=["dresses", "dress-silhouettes", "party"]),

dict(key="job-interview", kind="k2", lang="es", path="/es/outfits/entrevista-de-trabajo/",
     title="Qué ponerse para una entrevista de trabajo: outfits por sector",
     desc="Qué ponerse para una entrevista de trabajo según el sector: formal, business casual o creativo. Ideas para mujer y hombre y cómo probar el look antes de la cita.",
     h1="Qué ponerse para una entrevista de trabajo",
     intro="En una entrevista, la ropa no debe distraer: tiene que encajar con la empresa y hacerte sentir segura o seguro. Estas ideas te ayudan a elegir, y puedes probarte el look antes del gran día.",
     img="ex2-result",
     body="""<h2>Investiga el código de la empresa</h2>
<p>Mira las fotos del equipo en la web, en LinkedIn o en las redes de la empresa. La regla habitual es vestir un punto más formal que el día a día de la oficina. Si dudas entre dos opciones, elige la más arreglada: siempre es más fácil quitarse la americana que echarla de menos.</p>
<h2>Outfits según el sector</h2>
<div class="table-scroll"><table>
<tr><th>Sector</th><th>Mujer</th><th>Hombre</th></tr>
<tr><td>Banca, derecho, consultoría</td><td>Traje de chaqueta con pantalón o falda, blusa lisa</td><td>Traje oscuro, camisa blanca o azul, corbata discreta</td></tr>
<tr><td>Oficina general, administración</td><td>Pantalón de vestir, blusa y americana</td><td>Chinos o pantalón de traje, camisa, americana sin corbata</td></tr>
<tr><td>Tecnología, startups</td><td>Pantalón recto o vaquero oscuro, camisa o jersey fino</td><td>Vaquero oscuro, camisa o polo, zapatillas limpias</td></tr>
<tr><td>Creativo, moda, diseño</td><td>Prenda con personalidad sobre base sencilla</td><td>Americana desestructurada, camiseta de calidad</td></tr>
<tr><td>Atención al público, comercio</td><td>Look cuidado acorde con la marca</td><td>Camisa y pantalón de vestir</td></tr>
</table></div>
<h2>Claves para acertar</h2>
<ol class="checks">
<li><b>Colores neutros:</b> azul marino, gris, negro, beige y blanco transmiten seriedad. Añade un toque de color en la blusa o la corbata si quieres.</li>
<li><b>Ajuste correcto:</b> nada demasiado ceñido ni demasiado grande. Mejor una talla que te deje sentarte y gesticular con comodidad.</li>
<li><b>Prendas sin arrugas ni manchas:</b> plancha la víspera y revisa botones y bajos.</li>
<li><b>Estampados discretos:</b> rayas finas o cuadros pequeños funcionan; los estampados grandes distraen.</li>
<li><b>Calzado cómodo y limpio:</b> vas a caminar, esperar y quizá subir escaleras.</li>
</ol>
<h2>Entrevista por videollamada</h2>
<p>En pantalla solo se ve de cintura para arriba, así que la camisa, la blusa o el jersey son lo más importante. Evita las rayas muy finas, que pueden vibrar en cámara, y los colores que se confunden con tu fondo. Un tono liso medio, como el azul o el verde apagado, suele quedar bien.</p>
<h2>Prueba el look antes</h2>
<p>Si vas a comprar algo nuevo para la entrevista, hazlo con tiempo. Sube una foto de cuerpo entero a Fashion Try On y prueba la blusa o la camisa que estás pensando, por ejemplo una camisa blanca o una de rayas del catálogo <b>Shirts</b>, o sube la foto de la americana de la tienda. Así puedes comparar colores y decidir con calma, y aún te quedará margen para pedir otra talla.</p>
<h2>El día antes</h2>
<ul>
<li>Pruébate todo el conjunto con los zapatos y el bolso o maletín.</li>
<li>Revisa que nada te apriete al sentarte.</li>
<li>Deja preparada una alternativa por si llueve o hace frío.</li>
</ul>
<h2>Complementos y cuidado personal</h2>
<p>Elige un bolso o una cartera donde quepan el currículum impreso y una libreta sin doblarlos. Las joyas, mejor discretas; el perfume, suave. Revisa que las uñas, el pelo y la barba estén cuidados: no se trata de impresionar, sino de que nada distraiga de lo que dices. Si hace frío, lleva un abrigo que no desentone con el resto del conjunto, porque es lo primero que verán al llegar.</p>""",
     faq=[("¿Qué ponerse para una entrevista de trabajo si eres mujer?", "Un pantalón de vestir o falda con blusa lisa y americana es una opción segura. En sectores muy formales, traje de chaqueta; en empresas tecnológicas, puede bastar un vaquero oscuro con una camisa cuidada."),
          ("¿Hay que llevar traje a una entrevista?", "Depende del sector. En banca, derecho o consultoría, sí. En oficinas más informales basta con americana y pantalón, y en startups un look business casual."),
          ("¿Qué colores son mejores para una entrevista?", "Los neutros: azul marino, gris, negro, beige y blanco. Un detalle de color en la blusa o la corbata da personalidad sin distraer."),
          ("¿Puedo vestir vaqueros en una entrevista?", "En empresas tecnológicas o creativas, un vaquero oscuro sin rotos con camisa o americana suele estar bien. En entornos formales, mejor evítalo.")],
     related=["business-casual", "suits-blazers", "shirts-blouses"]),

dict(key="date-night", kind="k2", lang="es", path="/es/outfits/cita/",
     title="Qué ponerse en una primera cita: outfits según el plan",
     desc="Qué ponerse en una primera cita según el plan: cena, café, cine, concierto o paseo. Ideas de outfit para sentirte cómoda y tú misma, y pruébatelo en tu foto antes.",
     h1="Qué ponerse en una cita",
     intro="El mejor outfit para una cita es el que te hace sentir cómoda y se parece a ti, adaptado al plan. Aquí tienes ideas concretas y una forma rápida de decidir entre dos opciones.",
     img="ex2-result",
     body="""<h2>Empieza por el plan</h2>
<p>No es lo mismo un café a media tarde que una cena en un restaurante o un concierto de pie. Pregunta (o imagina) dónde vais a estar, cuánto vais a caminar y si será dentro o fuera. A partir de ahí, elige un look un poco más cuidado que tu ropa de diario, pero sin que parezca un disfraz.</p>
<h2>Ideas según el plan</h2>
<ul>
<li><b>Café o paseo de día:</b> vaqueros rectos, blusa estampada o camiseta bonita y una cazadora; zapatillas limpias o bailarinas.</li>
<li><b>Cena en un restaurante:</b> vestido midi liso, o pantalón de tiro alto con top de satén; tacón cómodo o botín.</li>
<li><b>Cine o plan tranquilo:</b> jersey de punto fino, falda midi o vaquero oscuro; algo que no te apriete al sentarte.</li>
<li><b>Concierto o bar de copas:</b> top con algo de brillo, pantalón negro o falda, chaqueta de cuero; calzado para estar de pie.</li>
<li><b>Actividad al aire libre:</b> capas cómodas, pantalón práctico y una prenda con color que te ilumine la cara.</li>
</ul>
<h2>Para él</h2>
<p>Una camisa bien planchada o un polo de punto con chinos o un vaquero oscuro funcionan en casi cualquier plan. Añade una americana desestructurada o una sobrecamisa si la cena es más formal. Zapatos limpios: se nota más de lo que parece.</p>
<h2>Detalles que suman</h2>
<ol class="checks">
<li><b>Un color que te favorezca</b> cerca de la cara: es lo que más se ve cuando estáis sentados frente a frente.</li>
<li><b>Comodidad real:</b> si vas a pasar la noche colocándote la ropa, se notará.</li>
<li><b>Un solo protagonista:</b> un top especial o unos pendientes llamativos, no todo a la vez.</li>
<li><b>Capa extra:</b> una chaqueta o un cárdigan para el frío de la noche o el aire acondicionado.</li>
</ol>
<h2>Decidir entre dos opciones</h2>
<p>Si dudas entre la blusa de flores y el top de satén, pruébatelos en tu foto. En Fashion Try On subes una foto de cuerpo entero, eliges la primera prenda en el paso 2 y pulsas <b>Try On Outfit</b>; luego usas <b>Try Another Outfit</b> para la segunda y las comparas en <b>View History</b>. También es una buena forma de pedir opinión a una amiga sin probarte medio armario.</p>
<h2>Si vas a comprar algo nuevo</h2>
<p>Hazlo con unos días de margen para recibirlo y probártelo de verdad. Lava o plancha la prenda antes, quita etiquetas y comprueba que puedes sentarte, caminar y levantar los brazos sin problema.</p>
<h2>Qué evitar</h2>
<ul>
<li>Estrenar unos zapatos el mismo día: las rozaduras arruinan cualquier plan.</li>
<li>Una prenda que te obligue a recolocarte todo el tiempo, como un escote que se mueve o una falda que se sube.</li>
<li>Vestir de forma muy distinta a tu estilo habitual: la otra persona quiere conocerte a ti.</li>
<li>Olvidar el tiempo: una cita en una terraza en primavera puede refrescar mucho al anochecer.</li>
</ul>""",
     faq=[("¿Qué ponerse en una primera cita?", "Algo un poco más cuidado que tu ropa diaria y adaptado al plan: vaqueros y blusa para un café, vestido midi o pantalón con top para una cena."),
          ("¿Vestido o pantalón para una cita?", "Los dos funcionan. Elige lo que te haga sentir más cómoda y segura según el plan y el tiempo."),
          ("¿Qué ponerse en una cita si eres hombre?", "Un vaquero oscuro o chinos con camisa o polo de punto, y una americana desestructurada si el plan es más formal.")],
     related=["party", "dresses", "shirts-blouses"]),

dict(key="city-vacation", kind="k2", lang="es", path="/es/outfits/viaje-ciudad/",
     title="Qué ropa llevar a un viaje de ciudad: maleta y outfits",
     desc="Qué ropa llevar a un viaje urbano o escapada de fin de semana: maleta cápsula, outfits para caminar todo el día y cenar, y cómo probar las prendas nuevas antes.",
     h1="Outfits para un viaje de ciudad",
     intro="En una escapada urbana caminas mucho, entras en museos, iglesias y restaurantes, y quieres salir bien en las fotos. Una maleta pequeña y bien pensada lo resuelve.",
     img="ex1-result",
     body="""<h2>La idea: una maleta cápsula</h2>
<p>En lugar de llevar un conjunto distinto para cada día, elige unas pocas prendas que combinen todas entre sí. Con una paleta de dos o tres colores base (por ejemplo, azul marino, blanco y beige) y uno o dos de acento, puedes formar muchos looks con poco peso.</p>
<h2>Una lista orientativa para cuatro días</h2>
<ul>
<li>2 partes de abajo: un vaquero recto y un pantalón fluido o una falda midi.</li>
<li>3 o 4 partes de arriba: camisetas lisas, una camisa o blusa y un top algo más arreglado.</li>
<li>1 vestido que sirva de día con zapatillas y de noche con sandalia.</li>
<li>1 capa: cazadora vaquera, trench o cárdigan, según la estación.</li>
<li>2 pares de zapatos: zapatillas cómodas ya usadas y un par algo más elegante.</li>
<li>1 pañuelo o fular: abriga, cubre hombros en templos e iglesias y cambia el look.</li>
</ul>
<h2>Claves para viajar a gusto</h2>
<ol class="checks">
<li><b>Calzado probado:</b> nunca estrenes zapatos en un viaje de 20.000 pasos al día.</li>
<li><b>Tejidos que no se arrugan:</b> punto, crepé, mezclas con algo de elastán y algodones gruesos.</li>
<li><b>Capas:</b> por la mañana hace fresco y por la tarde calor; los museos suelen tener aire acondicionado.</li>
<li><b>Bolsillos y bolso cruzado:</b> cómodos y más seguros en zonas con mucha gente.</li>
<li><b>Normas de visita:</b> algunos templos, mezquitas e iglesias piden hombros y rodillas cubiertos.</li>
</ol>
<h2>Según el destino</h2>
<div class="table-scroll"><table>
<tr><th>Clima</th><th>Imprescindibles</th></tr>
<tr><td>Ciudad en verano</td><td>Vestidos y faldas de algodón o lino, sandalias cómodas, gorra</td></tr>
<tr><td>Entretiempo</td><td>Trench, jersey fino, vaquero, botines o zapatillas</td></tr>
<tr><td>Invierno</td><td>Abrigo de lana, jerséis de punto, botas impermeables, gorro</td></tr>
<tr><td>Ciudad lluviosa</td><td>Chaqueta impermeable con capucha, calzado que no cale</td></tr>
</table></div>
<h2>Pensando en las fotos</h2>
<p>Los colores lisos y vivos destacan sobre fondos de piedra o de calles antiguas; un vestido rojo o amarillo se ve muy bien en fotos de viaje. Si compras alguna prenda especial para el viaje, pruébatela antes en tu foto con Fashion Try On: sube la imagen del producto en el paso 2 y comprueba si el color y el largo encajan con lo que ya llevas en la maleta.</p>
<h2>Antes de cerrar la maleta</h2>
<p>Coloca todas las prendas sobre la cama y forma al menos un look por día. Si una prenda solo combina con otra, déjala. Deja algo de espacio libre por si compras algo allí.</p>
<h2>Un ejemplo de rotación</h2>
<p>Día 1: vaquero, camiseta blanca, cazadora y zapatillas. Día 2: vestido con zapatillas para pasear y la misma prenda con sandalia y pendientes para cenar. Día 3: falda midi o pantalón fluido con la blusa y el pañuelo. Día 4: vaquero con el top más arreglado y la capa de abrigo. Con estas pocas piezas tienes looks distintos en las fotos sin cargar una maleta grande, y si una prenda se mancha, siempre hay otra que combina con el resto.</p>""",
     faq=[("¿Qué ropa llevar a un viaje de cuatro días a una ciudad?", "Dos partes de abajo, tres o cuatro de arriba, un vestido, una capa de abrigo y dos pares de zapatos cómodos, todo en colores que combinen entre sí."),
          ("¿Qué zapatos llevar para caminar mucho en un viaje?", "Zapatillas o botines ya usados y cómodos. Lleva un segundo par algo más arreglado para la noche."),
          ("¿Cómo hacer una maleta cápsula?", "Elige dos o tres colores base y uno o dos de acento, y quédate solo con prendas que combinen con al menos otras dos.")],
     related=["weekend-casual", "jackets-coats", "dresses"]),

dict(key="business-casual", kind="k2", lang="es", path="/es/outfits/business-casual/",
     title="Business casual: qué significa y outfits para la oficina",
     desc="Qué es el business casual y cómo vestirlo en la oficina: prendas clave, combinaciones para mujer y hombre, lo que no encaja y cómo probar los looks en tu foto.",
     h1="Business casual: cómo vestir en la oficina",
     intro="Business casual es el término más habitual en las empresas y también el más confuso. En resumen: arreglado sin traje completo. Así se traduce en prendas y combinaciones reales.",
     img="ex2-result",
     body="""<h2>Qué significa business casual</h2>
<p>Es un punto intermedio entre el traje formal y la ropa de fin de semana. Se aceptan pantalones de vestir, chinos, faldas midi, camisas, blusas, jerséis finos y americanas sin necesidad de ir conjuntado. Según la empresa, puede incluir vaqueros oscuros los viernes o a diario. Lo que casi siempre queda fuera: chándal, chanclas, ropa de playa y camisetas con mensajes.</p>
<h2>Prendas clave</h2>
<div class="table-scroll"><table>
<tr><th>Prenda</th><th>Mujer</th><th>Hombre</th></tr>
<tr><td>Parte de abajo</td><td>Pantalón de vestir, pantalón recto o wide leg, falda midi</td><td>Chinos, pantalón de lana, vaquero oscuro si se permite</td></tr>
<tr><td>Parte de arriba</td><td>Blusa, camisa, jersey fino, top de punto</td><td>Camisa sin corbata, polo de punto, jersey de pico</td></tr>
<tr><td>Capa</td><td>Americana, cárdigan largo</td><td>Americana desestructurada, sobrecamisa</td></tr>
<tr><td>Calzado</td><td>Mocasines, bailarinas, botines, tacón medio</td><td>Mocasines, zapatos derby, zapatillas de piel lisas</td></tr>
</table></div>
<h2>Cinco combinaciones que funcionan</h2>
<ol>
<li>Pantalón recto azul marino, blusa de seda blanca y mocasines.</li>
<li>Falda plisada midi, jersey fino de cuello redondo y botines.</li>
<li>Vaquero oscuro sin rotos, camisa de rayas y americana beige.</li>
<li>Chinos beige, camisa azul claro y jersey de pico gris (para él).</li>
<li>Vestido camisero liso con cinturón y bailarinas.</li>
</ol>
<h2>Claves para acertar</h2>
<ol class="checks">
<li><b>Una prenda estructurada:</b> una americana o una camisa con cuello eleva cualquier look.</li>
<li><b>Tejidos cuidados:</b> sin bolitas, arrugas ni desgastes.</li>
<li><b>Colores fáciles:</b> neutros como base y un color o estampado discreto como acento.</li>
<li><b>Observa a tu equipo:</b> la norma real de cada oficina se aprende mirando a quien lleva tiempo allí.</li>
</ol>
<h2>Crear un armario de oficina sin comprar de más</h2>
<p>Antes de comprar, piensa con qué tres prendas que ya tienes combinará la nueva. Si dudas con una blusa o una americana, pruébatela en tu foto con Fashion Try On: puedes elegir camisas del catálogo <b>Shirts</b>, como la White Silk Blouse o la Striped Button-Up, o subir la foto del producto de la tienda. Ver la prenda sobre ti ayuda a evitar compras que luego se quedan en el armario.</p>
<h2>Teletrabajo y videollamadas</h2>
<p>En las reuniones por vídeo cuenta lo que se ve de cintura para arriba: una camisa, una blusa o un jersey fino en un color liso que contraste con tu fondo es suficiente para un aspecto profesional.</p>
<h2>Errores habituales</h2>
<ul>
<li><b>Ir demasiado informal:</b> la sudadera y las zapatillas de correr suelen quedar fuera, aunque el ambiente sea relajado.</li>
<li><b>Ir demasiado formal:</b> un traje completo con corbata puede verse fuera de lugar en una oficina business casual.</li>
<li><b>Descuidar los zapatos:</b> unas zapatillas gastadas estropean un conjunto cuidado.</li>
<li><b>Olvidar el aire acondicionado:</b> ten siempre a mano una americana o un cárdigan.</li>
</ul>
<h2>Adaptar el look a cada día</h2>
<p>Una americana colgada en la oficina es un recurso rápido: con ella, un vaquero oscuro y una camiseta lisa pasan a ser aptos para una reunión inesperada con clientes. Los viernes, si la empresa lo permite, puedes cambiar la camisa por un polo de punto o un jersey fino.</p>""",
     faq=[("¿Qué es el business casual?", "Un código de vestimenta de oficina entre el traje formal y la ropa informal: pantalón de vestir o chinos, camisa o blusa, jersey fino y americana opcional, sin necesidad de corbata."),
          ("¿Se pueden llevar vaqueros en business casual?", "En muchas empresas sí, si son oscuros, sin rotos y se combinan con camisa, blusa o americana. Revisa la norma de tu oficina."),
          ("¿Qué zapatos son business casual?", "Mocasines, bailarinas, botines, zapatos derby y zapatillas de piel lisas y limpias. Evita chanclas y zapatillas deportivas muy técnicas.")],
     related=["job-interview", "suits-blazers", "shirts-blouses"]),

dict(key="party", kind="k2", lang="es", path="/es/outfits/fiesta/",
     title="Outfits de fiesta: qué ponerse para salir, Nochevieja y más",
     desc="Ideas de outfit para una fiesta: cumpleaños, cena de empresa, Nochevieja o fiesta en casa. Brillo, colores y prendas clave, y cómo probarte el look en tu foto antes.",
     h1="Outfits de fiesta",
     intro="Una fiesta es la ocasión perfecta para llevar esa prenda especial que no te pones a diario. Elige según el tipo de fiesta y prueba antes cómo te queda el brillo o el color.",
     img="ex1-result",
     body="""<h2>Primero, qué tipo de fiesta</h2>
<p>Una cena de empresa en diciembre, un cumpleaños en un bar, una fiesta en casa de amigos o una Nochevieja con cotillón piden niveles muy distintos de arreglo. Pregunta al anfitrión si hay código de vestimenta o temática y piensa en cuántas horas vas a estar de pie y bailando.</p>
<h2>Ideas según la ocasión</h2>
<div class="table-scroll"><table>
<tr><th>Fiesta</th><th>Para ella</th><th>Para él</th></tr>
<tr><td>Cena de empresa</td><td>Vestido midi liso o pantalón de satén con blusa</td><td>Americana, camisa sin corbata, pantalón de vestir</td></tr>
<tr><td>Cumpleaños en un bar</td><td>Top con brillo, vaquero oscuro o falda, botines</td><td>Camisa oscura o polo de punto, vaquero</td></tr>
<tr><td>Nochevieja</td><td>Vestido de lentejuelas, satén o terciopelo</td><td>Traje oscuro o americana de terciopelo</td></tr>
<tr><td>Fiesta en casa</td><td>Jersey especial, falda midi o pantalón cómodo</td><td>Jersey fino, chinos o vaquero</td></tr>
<tr><td>Fiesta de verano</td><td>Vestido de volantes o de color vivo, sandalias</td><td>Camisa de lino o estampada</td></tr>
</table></div>
<h2>Cómo llevar el brillo</h2>
<ol class="checks">
<li><b>Una sola pieza brillante:</b> si el top tiene lentejuelas, deja la parte de abajo lisa y mate.</li>
<li><b>Satén con cuidado:</b> refleja la luz y marca el cuerpo; los cortes al bies y fluidos son más agradecidos.</li>
<li><b>Terciopelo en invierno:</b> en negro, verde botella o burdeos se ve elegante sin esfuerzo.</li>
<li><b>Metalizados en detalles:</b> un bolso o unos zapatos dorados o plateados bastan para dar aire festivo.</li>
</ol>
<h2>Colores de fiesta</h2>
<p>El negro siempre funciona, pero las fiestas también son un buen momento para el rojo, el fucsia, el verde esmeralda o el azul cobalto. Un vestido rojo de volantes, como el de nuestro ejemplo, es una opción alegre para una fiesta de verano o un cumpleaños.</p>
<h2>Pruébatelo antes</h2>
<p>Las prendas de fiesta son las que más cuesta imaginar: el brillo, el escote y el largo cambian mucho de la foto de la tienda a ti. Guarda la imagen del vestido o el top, súbela en el paso 2 de Fashion Try On con tu foto de cuerpo entero y compara un par de opciones antes de pedir. Puedes compartir el resultado con quien vaya contigo para coordinar los looks.</p>
<h2>Comodidad para toda la noche</h2>
<ul>
<li>Zapatos con los que puedas bailar; lleva unos planos plegables si la noche es larga.</li>
<li>Una chaqueta o abrigo para la salida y el regreso.</li>
<li>Un bolso pequeño donde quepan móvil, llaves y pintalabios.</li>
</ul>
<h2>Ideas para reutilizar la prenda</h2>
<p>Una prenda de fiesta rinde más si puedes llevarla en otras ocasiones. Un top de lentejuelas combina con un vaquero y una americana para una cena; una falda de satén se lleva de día con un jersey de punto y zapatillas; un vestido de terciopelo liso sirve para las fiestas de Navidad y para una boda de invierno. Antes de comprar, imagina al menos dos looks más con esa misma pieza.</p>""",
     faq=[("¿Qué ponerse para una cena de empresa?", "Algo arreglado pero no de gala: un vestido midi liso, un pantalón de satén con blusa o, para ellos, americana con camisa sin corbata."),
          ("¿Qué ponerse en Nochevieja?", "Es la noche del brillo: lentejuelas, satén o terciopelo, en vestido o en top con pantalón. Combina una sola pieza brillante con el resto liso."),
          ("¿Cómo llevar lentejuelas sin pasarse?", "Elige una sola prenda con lentejuelas y combínala con piezas lisas y mates, y complementos sencillos.")],
     related=["date-night", "dresses", "wedding-guest"]),

dict(key="weekend-casual", kind="k2", lang="es", path="/es/outfits/fin-de-semana/",
     title="Outfits casual de fin de semana: cómodos y con estilo",
     desc="Ideas de outfit casual para el fin de semana: brunch, recados, paseo o plan con amigos. Básicos que combinan, capas y cómo probar las prendas nuevas en tu foto.",
     h1="Outfits casual para el fin de semana",
     intro="El fin de semana pide comodidad, pero no por eso tienes que salir siempre con lo mismo. Con unos cuantos básicos bien elegidos se forman looks informales que funcionan en casi cualquier plan.",
     img="ex3-result",
     body="""<h2>Los básicos que más rinden</h2>
<ul>
<li><b>Un vaquero recto o mom fit</b> en azul medio.</li>
<li><b>Camisetas lisas</b> en blanco, gris y negro, y alguna de color.</li>
<li><b>Una camisa de cuadros o de rayas</b> que sirve como camisa o como capa abierta.</li>
<li><b>Un jersey de punto</b> cómodo, de cuello redondo o de pico.</li>
<li><b>Una sudadera lisa</b> de buena calidad.</li>
<li><b>Una cazadora vaquera o una sobrecamisa</b> para entretiempo.</li>
<li><b>Zapatillas blancas</b> limpias.</li>
</ul>
<h2>Looks según el plan</h2>
<ol>
<li><b>Brunch:</b> vaquero, top de flores o blusa estampada y zapatillas blancas.</li>
<li><b>Recados y compras:</b> pantalón cómodo, camiseta, sobrecamisa y bolso cruzado.</li>
<li><b>Paseo por el campo o el parque:</b> leggings o pantalón técnico, jersey y chaqueta ligera.</li>
<li><b>Tarde con amigos:</b> falda midi plisada, camiseta metida y cazadora vaquera.</li>
<li><b>Planes en casa con visita:</b> punto suave, pantalón ancho y calcetines bonitos.</li>
</ol>
<h2>Para él</h2>
<p>Vaquero o chinos, camiseta de buena calidad o polo, sobrecamisa o jersey, y zapatillas limpias. Una camisa de cuadros abierta encima de una camiseta es un clásico de fin de semana que funciona casi todo el año.</p>
<h2>Trucos para que casual no sea desaliñado</h2>
<ol class="checks">
<li><b>Ajuste:</b> una camiseta que te queda bien eleva más el look que cualquier tendencia.</li>
<li><b>Metido por delante:</b> meter solo la parte delantera de la camiseta o el jersey marca la cintura sin esfuerzo.</li>
<li><b>Una capa:</b> una sobrecamisa o un cárdigan da intención a un conjunto básico.</li>
<li><b>Un punto de color:</b> un top amarillo o una blusa de flores alegran una base neutra.</li>
</ol>
<h2>Renovar sin llenar el armario</h2>
<p>Muchas compras de fin de semana acaban sin usarse porque no combinan con lo que ya tenemos. Antes de pedir esa camiseta o esa camisa nueva, pruébatela en tu foto con Fashion Try On: sube la imagen del producto en el paso 2 o elige una de las camisas del catálogo, como la Checkered Shirt. Si te convence el resultado, piensa en tres combinaciones con tu ropa actual antes de comprar.</p>
<h2>Capas para todo el año</h2>
<p>La clave de un buen look de fin de semana es poder ponerse y quitarse capas. En primavera y otoño, una camiseta, una camisa abierta y una cazadora vaquera te cubren desde la mañana fresca hasta el mediodía. En invierno, un jersey de punto sobre una camiseta de manga larga y un abrigo acolchado corto mantienen el aire informal. En verano, basta con una prenda ligera y una sobrecamisa de lino para la tarde.</p>
<h2>Colores fáciles de combinar</h2>
<p>Si quieres vestirte rápido el sábado por la mañana, construye tu ropa de fin de semana sobre azul vaquero, blanco, gris y un tono tierra como el beige o el verde oliva. Con esa base, cualquier prenda de color o estampada encaja sin pensarlo mucho. Un top amarillo o una camisa de rayas son buenas maneras de añadir alegría sin perder la comodidad.</p>""",
     faq=[("¿Qué ponerse un sábado para salir de día?", "Un vaquero con una blusa estampada o una camiseta bonita, una cazadora o sobrecamisa y zapatillas blancas funcionan en casi cualquier plan."),
          ("¿Cómo vestir casual sin parecer desaliñado?", "Cuida el ajuste de las prendas, añade una capa como una sobrecamisa o un cárdigan, y elige calzado limpio."),
          ("¿Qué básicos debe tener un armario casual?", "Un buen vaquero, camisetas lisas, una camisa de cuadros o rayas, un jersey de punto, una cazadora vaquera y zapatillas blancas.")],
     related=["tops-tshirts", "pants-jeans", "city-vacation"]),

dict(key="how-virtual-try-on-works", kind="k3", lang="es", path="/es/guias/como-funciona-probador-virtual/",
     title="Cómo funciona un probador virtual de ropa con IA",
     desc="Qué es un probador virtual de ropa, cómo la IA genera tu imagen con la prenda puesta, qué muestra y qué no (la talla) y cómo lograr resultados realistas.",
     h1="Cómo funciona un probador virtual de ropa",
     intro="Un probador virtual te enseña una prenda sobre tu propia foto, sin ir a la tienda. Te explicamos qué hace la IA, qué puedes esperar del resultado y cómo sacarle partido.",
     img="ex2-result",
     body="""<h2>Qué es un probador virtual</h2>
<p>Es una herramienta que combina dos imágenes: una foto tuya y la foto de una prenda. A partir de ellas, un modelo de inteligencia artificial genera una imagen nueva en la que apareces con esa prenda puesta, manteniendo tu cara, tu postura y el fondo. No es un espejo ni un escáner 3D: es una vista previa del estilo y el color sobre ti.</p>
<h2>Qué hace la IA, paso a paso</h2>
<ol>
<li><b>Analiza tu foto:</b> detecta tu cuerpo, tu postura y la ropa que llevas.</li>
<li><b>Analiza la prenda:</b> identifica su forma, su color, su estampado y detalles como el cuello o las mangas.</li>
<li><b>Genera la imagen:</b> sustituye tu ropa por la nueva prenda adaptándola a tu postura, con pliegues y sombras plausibles.</li>
</ol>
<h2>Cómo se hace en Fashion Try On</h2>
<ol>
<li><b>Upload Your Photo:</b> subes una foto tuya de cuerpo entero.</li>
<li><b>Choose Clothing:</b> eliges <b>Browse</b> para explorar la colección (Shirts, Dresses, Jackets, Pants) o <b>Upload</b> para subir la foto de una prenda de cualquier tienda.</li>
<li><b>Select Gender:</b> eliges None, Female o Male y pulsas <b>Try On Outfit</b>.</li>
</ol>
<p>Aparece "Your Virtual Try-On Result" y puedes guardarlo con <b>Save to Photos</b>, compartirlo con <b>Share</b>, probar otra prenda con <b>Try Another Outfit</b> o revisar tus pruebas en <b>View History</b>. La app se descarga gratis e incluye una prueba gratuita; para hacer más hay compras dentro de la app.</p>
<h2>Qué muestra y qué no</h2>
<div class="table-scroll"><table>
<tr><th>Sí te ayuda a ver</th><th>No te dice</th></tr>
<tr><td>Si el color favorece tu tono de piel</td><td>Si una talla concreta te quedará bien</td></tr>
<tr><td>Cómo queda el corte y el largo en tu silueta</td><td>El tacto o el grosor real del tejido</td></tr>
<tr><td>Si el estampado es demasiado grande o pequeño</td><td>Las transparencias exactas</td></tr>
<tr><td>Cómo combina con tu estilo</td><td>Cómo se moverá al caminar</td></tr>
</table></div>
<h2>Cómo conseguir resultados realistas</h2>
<ol class="checks">
<li><b>Foto de cuerpo entero:</b> de la cabeza a los pies, de pie y de frente.</li>
<li><b>Buena luz:</b> uniforme, sin contraluz ni sombras fuertes.</li>
<li><b>Ropa ajustada:</b> una base sencilla permite colocar mejor la nueva prenda.</li>
<li><b>Fondo despejado:</b> solo tú en la imagen.</li>
<li><b>Foto de la prenda clara:</b> de frente, entera, sobre fondo liso o puesta en una modelo.</li>
</ol>
<p>Nuestra herramienta para revisar tu foto te ayuda a comprobar estos puntos en un minuto.</p>
<h2>Privacidad y consentimiento</h2>
<p>Sube solo fotos tuyas o de personas adultas que hayan dado su permiso. Antes de usar cualquier app de este tipo, lee su política de privacidad para saber cómo trata tus imágenes.</p>
<h2>Para qué sirve en la práctica</h2>
<p>Lo más útil es comparar. Si dudas entre dos colores del mismo vestido, entre una blusa estampada y una lisa o entre una americana corta y una larga, probar ambas sobre tu foto te da una respuesta visual rápida. También sirve para pedir opinión: compartir dos resultados con una amiga es más claro que enviarle enlaces de la tienda.</p>""",
     faq=[("¿Qué es un probador virtual de ropa?", "Una herramienta que usa IA para generar una imagen tuya con una prenda puesta a partir de tu foto y de la foto de la prenda."),
          ("¿Un probador virtual muestra la talla correcta?", "No. Muestra el estilo, el color y el corte sobre ti, pero no el ajuste de una talla concreta. Para la talla, consulta la guía de la tienda."),
          ("¿Qué foto necesito para un probador virtual?", "Una foto nítida de cuerpo entero, de pie y de frente, con buena luz, ropa ajustada y sin otras personas."),
          ("¿Puedo usar fotos de ropa de cualquier tienda?", "En Fashion Try On, sí: sube la foto del producto con Upload en el paso 2.")],
     related=["shop-online-smarter", "mens-virtual-try-on", "dresses"]),

dict(key="shop-online-smarter", kind="k3", lang="es", path="/es/guias/comprar-ropa-online/",
     title="Cómo comprar ropa online sin equivocarte y con menos devoluciones",
     desc="Consejos para comprar ropa online con acierto: medidas, guía de tallas, composición, opiniones y probar el estilo antes de pagar. Menos devoluciones y dudas.",
     h1="Cómo comprar ropa online con menos devoluciones",
     intro="Devolver ropa cuesta tiempo, envíos y paciencia. Con unos hábitos sencillos antes de pagar, aciertas más a menudo con la talla, el estilo y la calidad.",
     img="screen-3",
     body="""<h2>Antes de abrir la tienda</h2>
<ol class="checks">
<li><b>Ten tus medidas a mano:</b> pecho, cintura, cadera y largo de pierna, apuntadas en el móvil. Así comparas en segundos.</li>
<li><b>Identifica tus prendas de referencia:</b> elige un pantalón, una camisa y un vestido que te queden perfectos y mídelos en plano.</li>
<li><b>Sabe qué necesitas:</b> una lista corta evita compras impulsivas que luego se devuelven.</li>
</ol>
<h2>En la ficha del producto</h2>
<h3>Guía de tallas de la marca</h3>
<p>No te fíes solo de la letra o el número: cada marca tiene su propia guía. Compara tus medidas con las de la tabla y, si estás entre dos tallas, lee las notas de ajuste. Si compras en una tienda de otro país, el conversor de tallas te da una primera referencia.</p>
<h3>Medidas de la prenda</h3>
<p>Algunas tiendas dan el largo total, el ancho de pecho o el largo de manga. Compáralos con tus prendas de referencia: es la forma más fiable de acertar.</p>
<h3>Composición</h3>
<p>El elastán da elasticidad; el lino y el algodón 100 % no ceden; la viscosa puede encoger. La composición también te dice si la prenda será fresca, abrigada o se arrugará con facilidad.</p>
<h3>Altura y talla de la modelo</h3>
<p>Muchas tiendas indican cuánto mide la modelo y qué talla lleva. Te ayuda a imaginar el largo en tu cuerpo.</p>
<h3>Opiniones de otros compradores</h3>
<p>Busca comentarios sobre si la prenda talla grande o pequeño, si transparenta y cómo queda el color en persona. Las fotos de clientes son oro.</p>
<h2>Prueba el estilo antes de pagar</h2>
<p>Muchas devoluciones no son por la talla, sino porque la prenda "no era como esperaba": el color no favorecía, el largo no convencía o el estampado era excesivo. Un probador virtual ayuda justo con eso. Con Fashion Try On subes tu foto de cuerpo entero, subes la foto del producto en el paso 2 y ves cómo te quedan el estilo y el color. Si dudas entre varias opciones, compáralas en el historial y compra solo la que te convence.</p>
<h2>Hábitos que ahorran devoluciones</h2>
<ul>
<li>Evita pedir la misma prenda en tres tallas "por si acaso": encarece y complica.</li>
<li>Lee la política de devoluciones: plazo, coste y si se puede devolver en tienda.</li>
<li>Pruébatelo en casa con calma y con los zapatos con los que lo llevarías.</li>
<li>No quites etiquetas hasta estar segura o seguro.</li>
<li>Piensa en tres combinaciones con tu ropa actual antes de quedártelo.</li>
</ul>
<h2>Cuando algo no funciona</h2>
<p>Si devuelves, apunta el motivo: talla grande, tejido fino, color distinto. Con el tiempo sabrás qué marcas y qué cortes te funcionan y comprarás con más seguridad.</p>
<h2>Fíjate en las fotos de producto</h2>
<p>Revisa todas las imágenes de la ficha, no solo la principal: la de espaldas, la de detalle del tejido y, si hay, el vídeo. La luz de estudio puede cambiar el color, así que compara con las fotos de clientes cuando existan.</p>""",
     faq=[("¿Cómo acertar con la talla al comprar ropa online?", "Tómate medidas, compáralas con la guía de tallas de la marca, revisa las medidas de la prenda y lee las opiniones sobre si talla grande o pequeño."),
          ("¿Cómo evitar devoluciones de ropa?", "Comprueba la talla con tus medidas, lee la composición y las opiniones, y prueba el estilo y el color en tu foto con un probador virtual antes de pagar."),
          ("¿Un probador virtual sustituye la guía de tallas?", "No. El probador muestra el estilo y el color; la talla debes elegirla con tus medidas y la guía de la tienda.")],
     related=["how-to-measure-yourself", "how-virtual-try-on-works", "pants-jeans"]),

dict(key="how-to-measure-yourself", kind="k3", lang="es", path="/es/guias/como-tomarse-medidas/",
     title="Cómo tomarse medidas para comprar ropa online",
     desc="Cómo tomarse medidas para comprar ropa: pecho, cintura, cadera, pierna, cuello y hombros con cinta métrica, paso a paso, y cómo usarlas con la guía de tallas.",
     h1="Cómo tomarse medidas para comprar ropa",
     intro="Con una cinta métrica y cinco minutos tendrás las medidas que piden todas las guías de tallas. Apúntalas una vez y compra online con mucha más seguridad.",
     img="screen-3",
     body="""<h2>Lo que necesitas</h2>
<ul>
<li>Una cinta métrica flexible de costura (no la metálica de obra).</li>
<li>Ropa interior o ropa fina y ajustada.</li>
<li>Un espejo, o mejor, alguien que te ayude.</li>
<li>Una nota en el móvil para apuntar en centímetros.</li>
</ul>
<h2>Las medidas principales</h2>
<ol class="checks">
<li><b>Pecho o busto:</b> rodea la parte más prominente del pecho, con la cinta paralela al suelo y pasando por debajo de las axilas. No aprietes.</li>
<li><b>Cintura:</b> mide en la parte más estrecha del torso, normalmente un poco por encima del ombligo. Relaja el abdomen.</li>
<li><b>Cadera:</b> rodea la parte más ancha de los glúteos, con los pies juntos.</li>
<li><b>Largo de pierna (entrepierna):</b> desde la entrepierna hasta el suelo, por la cara interior de la pierna, descalza o descalzo.</li>
<li><b>Altura:</b> descalza, apoyada en una pared.</li>
</ol>
<h2>Medidas extra según la prenda</h2>
<div class="table-scroll"><table>
<tr><th>Medida</th><th>Cómo tomarla</th><th>Útil para</th></tr>
<tr><td>Cuello</td><td>Alrededor de la base del cuello, dejando un dedo de holgura</td><td>Camisas de vestir de hombre</td></tr>
<tr><td>Hombros</td><td>De la punta de un hombro a la otra, por la espalda</td><td>Americanas, abrigos, camisas</td></tr>
<tr><td>Largo de brazo</td><td>Del hombro a la muñeca, con el brazo algo doblado</td><td>Chaquetas y camisas</td></tr>
<tr><td>Bajo pecho</td><td>Justo debajo del pecho</td><td>Sujetadores y tops con soporte</td></tr>
</table></div>
<h2>Errores frecuentes</h2>
<ul>
<li>Medir sobre ropa gruesa: suma centímetros que luego no están.</li>
<li>Apretar la cinta o dejarla torcida por detrás.</li>
<li>Meter tripa o hinchar el pecho.</li>
<li>Usar medidas de hace años: revísalas de vez en cuando.</li>
</ul>
<h2>Cómo usar tus medidas</h2>
<p>Busca la guía de tallas de la marca y compara tus medidas con su tabla, no con la talla que sueles llevar en otra tienda. Si tus medidas caen en dos tallas distintas (por ejemplo, pecho de una y cadera de otra), prioriza la zona más ajustada de la prenda: la cadera en un pantalón, el pecho en una camisa. Para tiendas de otros países, el conversor de tallas te orienta entre sistemas como el estadounidense, el británico o el europeo.</p>
<h2>Mide también tu ropa favorita</h2>
<p>Extiende en plano una prenda que te quede perfecta y mide el ancho de pecho, el largo total y el largo de manga. Muchas tiendas publican estas medidas, y compararlas con tu prenda es aún más fiable que la tabla de tallas.</p>
<h2>Talla y estilo, dos decisiones distintas</h2>
<p>Las medidas responden a "¿me cabe?"; un probador virtual responde a "¿me gusta cómo me queda?". Con Fashion Try On puedes ver una prenda sobre tu foto para decidir el estilo y el color, y luego usar tus medidas para elegir la talla.</p>
<h2>Cada cuánto actualizarlas</h2>
<p>Revisa tus medidas cada pocos meses o antes de una compra importante, como un traje o un abrigo. Mide siempre a la misma hora del día y con la misma ropa, para que los números sean comparables entre una vez y otra.</p>""",
     faq=[("¿Cómo tomarse las medidas para comprar ropa?", "Con una cinta métrica flexible y ropa fina, mide el pecho por la parte más prominente, la cintura por la más estrecha y la cadera por la más ancha, con la cinta paralela al suelo."),
          ("¿Dónde se mide la cintura?", "En la parte más estrecha del torso, normalmente un poco por encima del ombligo, con el abdomen relajado."),
          ("¿Qué hago si estoy entre dos tallas?", "Prioriza la medida de la zona más ajustada de la prenda y lee las notas de ajuste y las opiniones de la tienda."),
          ("¿Cómo medir el cuello para una camisa?", "Rodea la base del cuello con la cinta dejando un dedo de holgura. Esa medida en centímetros es la talla de camisa europea.")],
     related=["shop-online-smarter", "pants-jeans", "suits-blazers"]),

dict(key="dress-silhouettes", kind="k3", lang="es", path="/es/guias/tipos-de-vestidos/",
     title="Tipos de vestidos: cortes, siluetas y a quién favorecen",
     desc="Tipos de vestidos: evasé, cruzado, tubo, recto, fit-and-flare, imperio, camisero, sirena y lencero. Qué es cada corte, a quién favorece y cuándo llevarlo.",
     h1="Tipos de vestidos: guía de cortes y siluetas",
     intro="Saber el nombre de cada corte de vestido te ayuda a buscar mejor online y a entender por qué unos te favorecen más que otros. Aquí tienes los principales, con consejos para elegir.",
     img="ex1-result",
     body="""<h2>Los cortes principales</h2>
<div class="table-scroll"><table>
<tr><th>Corte</th><th>Cómo es</th><th>Favorece porque</th></tr>
<tr><td>Evasé o línea A</td><td>Ajustado arriba y se abre en forma de A desde la cintura o el pecho</td><td>Equilibra caderas y marca la cintura sin ceñir</td></tr>
<tr><td>Cruzado (wrap)</td><td>Se cruza por delante y se ata a un lado; escote en V</td><td>Define la cintura y se adapta a muchos cuerpos</td></tr>
<tr><td>Tubo o lápiz (sheath)</td><td>Recto y ceñido que sigue la línea del cuerpo, a la rodilla</td><td>Elegante y estilizado; ideal para eventos formales</td></tr>
<tr><td>Recto o túnica (shift)</td><td>Recto desde los hombros, sin marcar la cintura</td><td>Cómodo; disimula la cintura y luce las piernas</td></tr>
<tr><td>Entallado con vuelo (fit-and-flare)</td><td>Ceñido hasta la cintura y falda con mucho vuelo</td><td>Crea una cintura marcada y efecto reloj de arena</td></tr>
<tr><td>Corte imperio</td><td>Costura justo bajo el pecho y falda fluida</td><td>Alarga las piernas y disimula el abdomen</td></tr>
<tr><td>Camisero</td><td>Como una camisa larga, con botones y cuello</td><td>Versátil; con cinturón marca la cintura</td></tr>
<tr><td>Sirena</td><td>Ceñido hasta la rodilla y se abre abajo</td><td>Muy formal; resalta las curvas</td></tr>
<tr><td>Lencero (slip dress)</td><td>Tirantes finos, al bies, en satén o seda</td><td>Fluye sobre el cuerpo; minimalista</td></tr>
</table></div>
<h2>Largos de vestido</h2>
<ul>
<li><b>Mini:</b> por encima de la rodilla, juvenil e informal.</li>
<li><b>A la rodilla:</b> el clásico de oficina y eventos.</li>
<li><b>Midi:</b> a media pantorrilla; el más versátil hoy en día.</li>
<li><b>Maxi o largo:</b> hasta el tobillo o el suelo, para verano o noche.</li>
</ul>
<h2>Escotes que cambian el resultado</h2>
<ul>
<li><b>En V:</b> alarga el cuello y estiliza el torso.</li>
<li><b>Redondo:</b> sencillo y versátil.</li>
<li><b>Barco:</b> ensancha visualmente los hombros.</li>
<li><b>Palabra de honor:</b> sin tirantes, luce hombros y cuello.</li>
<li><b>Halter:</b> se ata al cuello; resalta los hombros.</li>
</ul>
<h2>Cómo elegir tu corte</h2>
<ol class="checks">
<li><b>Piensa qué quieres resaltar:</b> la cintura, las piernas, los hombros o el escote.</li>
<li><b>Equilibra volúmenes:</b> si tienes más volumen arriba, un evasé o un fit-and-flare equilibra; si lo tienes abajo, un escote barco o mangas con detalle ayudan.</li>
<li><b>Ten en cuenta el tejido:</b> el mismo corte en punto se adapta más que en lino o en satén.</li>
<li><b>Pruébalo:</b> las reglas orientan, pero lo que cuenta es cómo te ves y te sientes.</li>
</ol>
<h2>Probar cortes sin ir a la tienda</h2>
<p>Si no sabes qué corte te favorece, prueba varios sobre tu foto. En Fashion Try On puedes explorar la categoría <b>Dresses</b> o subir fotos de vestidos con distintos cortes y compararlos en el historial, por ejemplo un evasé frente a un cruzado del mismo color.</p>
<h2>Qué corte para cada ocasión</h2>
<ul>
<li><b>Oficina:</b> tubo a la rodilla, camisero o recto en tejidos con cuerpo.</li>
<li><b>Boda de día:</b> evasé o cruzado midi en colores o estampados.</li>
<li><b>Boda de noche o gala:</b> sirena, lencero largo o fit-and-flare en satén.</li>
<li><b>Verano y vacaciones:</b> imperio, camisero o de volantes en algodón o lino.</li>
</ul>""",
     faq=[("¿Cuáles son los tipos de vestidos más comunes?", "Evasé o línea A, cruzado, tubo, recto, entallado con vuelo, imperio, camisero, sirena y lencero, además de los distintos largos: mini, a la rodilla, midi y maxi."),
          ("¿Qué vestido favorece a todas las siluetas?", "El evasé y el cruzado se consideran de los más versátiles porque marcan la cintura y se adaptan a muchos tipos de cuerpo."),
          ("¿Qué diferencia hay entre un vestido tubo y uno recto?", "El tubo se ciñe y sigue la forma del cuerpo; el recto cae suelto desde los hombros sin marcar la cintura."),
          ("¿Qué es un vestido fit-and-flare?", "Un vestido ajustado hasta la cintura con una falda de mucho vuelo, que crea una cintura muy marcada.")],
     related=["dresses", "wedding-guest", "skirts"]),

dict(key="mens-virtual-try-on", kind="k3", lang="es", path="/es/guias/probador-virtual-hombre/",
     title="Probador virtual de ropa para hombre: camisas, trajes y más",
     desc="Probador virtual de ropa para hombre: camisas, americanas, trajes, pantalones y chaquetas. Qué foto usar, qué revisar y cómo comprar online con más acierto.",
     h1="Probador virtual de ropa para hombre",
     intro="Muchos hombres compran ropa online por comodidad, y a menudo eligen siempre lo mismo por no arriesgar. Un probador virtual te deja ver colores y cortes nuevos sobre ti antes de comprar.",
     img="screen-3",
     body="""<h2>Por qué probar antes de comprar</h2>
<p>Una camisa de cuadros, una americana en un color distinto del azul marino o un pantalón más ancho pueden parecer arriesgados en la foto de la tienda. Verlos sobre tu propia foto te ayuda a salir de lo de siempre sin comprar a ciegas, y a elegir lo que de verdad encaja con tu estilo.</p>
<h2>Cómo usarlo con Fashion Try On</h2>
<ol>
<li><b>Upload Your Photo:</b> sube una foto de cuerpo entero, de pie y de frente, con camiseta ajustada y pantalón sencillo.</li>
<li><b>Choose Clothing:</b> explora el catálogo con <b>Browse</b> (por ejemplo, Black Formal Shirt, Striped Button-Up o Checkered Shirt en Shirts, o la categoría Jackets) o sube la foto de cualquier prenda con <b>Upload</b>.</li>
<li><b>Select Gender:</b> elige <b>Male</b> y pulsa <b>Try On Outfit</b>.</li>
</ol>
<h2>Qué prendas probar</h2>
<div class="table-scroll"><table>
<tr><th>Prenda</th><th>Qué revisar</th></tr>
<tr><td>Camisa</td><td>Color junto a la cara, tipo de cuello, rayas o cuadros a escala</td></tr>
<tr><td>Americana</td><td>Solapas, botonadura, largo, hombros</td></tr>
<tr><td>Traje</td><td>Color (marino, gris, negro, beige) y estilo completo</td></tr>
<tr><td>Pantalón</td><td>Corte (slim, recto, ancho), largo sobre el zapato</td></tr>
<tr><td>Chaqueta y abrigo</td><td>Largo, volumen, cuello</td></tr>
<tr><td>Jersey y polo</td><td>Grosor, cuello, color</td></tr>
</table></div>
<h2>Consejos para una buena foto</h2>
<ol class="checks">
<li><b>Cuerpo entero:</b> incluye los pies para juzgar el largo del pantalón.</li>
<li><b>Postura natural:</b> brazos ligeramente separados del cuerpo, sin cruzarlos.</li>
<li><b>Ropa base ajustada:</b> evita sudaderas holgadas o abrigos.</li>
<li><b>Luz uniforme y fondo despejado.</b></li>
</ol>
<h2>Ocasiones en las que ayuda</h2>
<ul>
<li><b>Una boda:</b> comparar un traje azul marino con uno gris o beige.</li>
<li><b>Una entrevista de trabajo:</b> elegir entre camisa blanca o azul claro bajo la americana.</li>
<li><b>La oficina:</b> renovar camisas para un estilo business casual.</li>
<li><b>El fin de semana:</b> probar una camisa de cuadros o una sobrecamisa.</li>
</ul>
<h2>La talla, aparte</h2>
<p>El probador muestra estilo y color, no si una talla concreta te quedará bien. Para camisas de vestir, mide el cuello; para americanas, el pecho; para pantalones, cintura y largo de pierna. Con esas medidas y la guía de la tienda, más nuestro conversor de tallas para marcas extranjeras, acertarás con mucha más frecuencia.</p>
<h2>Salir de los colores de siempre</h2>
<p>Muchos armarios masculinos se quedan en el azul, el gris y el negro. Son una buena base, pero añadir una camisa verde oliva, una americana beige o un jersey burdeos puede renovar el estilo sin esfuerzo. Lo difícil es imaginar cómo te quedará un color nuevo, y ahí la prueba sobre tu foto ayuda: compara el mismo modelo en dos o tres tonos y quédate con el que mejor encaje con tu piel y con lo que ya tienes.</p>
<h2>Compartir y decidir</h2>
<p>Después de cada prueba puedes guardar la imagen en Fotos o compartirla para pedir opinión. Es útil cuando compras ropa para un evento concreto, como una boda, y quieres coordinarte con tu pareja o con el resto de invitados.</p>""",
     faq=[("¿Hay probadores virtuales de ropa para hombre?", "Sí. En Fashion Try On seleccionas Male en el paso 3 y puedes probar camisas, chaquetas, pantalones o subir la foto de cualquier prenda."),
          ("¿Puedo probarme un traje con un probador virtual?", "Sí. Sube la foto del traje o la americana en el paso 2 y verás cómo te quedan el estilo y el color."),
          ("¿Qué foto debe usar un hombre para el probador virtual?", "Una foto de cuerpo entero, de pie y de frente, con camiseta ajustada, buena luz y fondo despejado.")],
     related=["suits-blazers", "shirts-blouses", "how-virtual-try-on-works"]),
]

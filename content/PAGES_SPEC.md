# Content pages for fashiontryon.app (content/pages_<lang>.py → PAGES list)

Site angle: "see clothes on you before you buy" — virtual try-on for ONLINE SHOPPING decisions. (Two sister sites cover
other angles — changeclothes.app: changing outfits/aesthetics in photos; bikinigenerator.com: swimwear. Do NOT write about
swimwear or aesthetic styles like "old money"/"Y2K" here.)

App facts you may use (from real screens / App Store listing only):
- Fashion Try On (iOS, iPhone & iPad; app UI English). Step 1 Upload Your Photo (full-body). Step 2 Choose Clothing: "Upload"
  your own clothing photo or "Browse" the built-in collection (categories seen: Shirts, Dresses, Jackets, Pants; items like
  White Silk Blouse, Pink Satin Shirt, Floral Print Blouse, Striped Button-Up, Black Formal Shirt, Checkered Shirt).
  Step 3 Select Gender: None / Female / Male. Button "Try On Outfit". Result "Your Virtual Try-On Result", Save to Photos,
  Share, Try Another Outfit, View History. Free version includes 1 try-on; in-app purchases for more.
- Real examples on the site: a woman in a pink cropped jacket/skirt → red tiered sundress; same woman → floral print
  blouse; a woman in a yellow camisole → yellow floral puff-sleeve top.
- DO NOT claim: prices, ratings, user numbers, accuracy %, "thousands of items", designer collections, size/fit prediction,
  fewer returns as a statistic, Android app. The try-on shows style/color/look, NOT size fit.

Every dict:
dict(key="dresses", kind="k1", lang="en", path="/try-on/dresses/",
     title="<=65 chars, search-friendly, no site name", desc="140-160 chars", h1="...", intro="2 sentences, plain text",
     img="ex1-result",  # one of ex1-result (red dress), ex2-result (floral blouse), ex3-result (yellow top), screen-3 (clothing picker)
     body="""HTML 450-700 words: <h2>, <h3>, <p>, <ul>/<ol>/<li>, <b>; optional <ol class="checks"> (each <li><b>Title</b> text</li>)
             and <div class="table-scroll"><table>…</table></div>. Practical and specific. Mention the app naturally 1-2 times,
             e.g. how to try this garment on (upload the product photo in Step 2).""",
     faq=[("Q?", "A"), ("Q?", "A"), ("Q?", "A")],  # 3-4 real search questions
     related=["key", "key", "key"])

Paths: EN k1 → /try-on/<slug>/, k2 → /outfits/<slug>/, k3 → /guides/<slug>/
       DE /de/anprobieren/<slug>/, /de/outfits/<slug>/, /de/ratgeber/<slug>/
       ES /es/probar/<slug>/, /es/outfits/<slug>/, /es/guias/<slug>/
       FR /fr/essayer/<slug>/, /fr/tenues/<slug>/, /fr/guides/<slug>/
       slug lowercase ASCII with hyphens, local search phrase (DE ae/oe/ue/ss).

Keys (all 20, this order):
k1 (try on by garment): dresses, shirts-blouses, jackets-coats, pants-jeans, skirts, knitwear, tops-tshirts, suits-blazers (incl. men)
k2 (outfit by occasion): wedding-guest, job-interview, date-night, city-vacation, business-casual, party, weekend-casual
k3 (guides): how-virtual-try-on-works, shop-online-smarter (fewer returns: tips, no stats), how-to-measure-yourself,
             dress-silhouettes (A-line, wrap, sheath, shift, fit-and-flare…), mens-virtual-try-on

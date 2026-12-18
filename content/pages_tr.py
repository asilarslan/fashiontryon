# Turkish content pages for fashiontryon.app (see PAGES_SPEC.md). App UI is English; app labels quoted in English.

PAGES = [
dict(key="dresses", kind="k1", lang="tr", path="/tr/sanal-deneme/elbise/",
     title="Elbiseyi Sanal Dene: Almadan Önce Üstünde Gör",
     desc="Kendi fotoğrafınla elbiseleri sanal olarak dene. Online sipariş vermeden önce boyu, yakayı, rengi ve silüeti üstünde nasıl kontrol edeceğini adım adım öğren.",
     h1="Elbiseler için sanal kabin",
     intro="Elbise, ürün fotoğrafından anlaşılması en zor parçadır; çünkü boy, yaka ve kesim farklı bir vücutta bambaşka durur. Bir elbiseyi kendi fotoğrafında nasıl önizleyeceğini ve sepeti onaylamadan önce nelere bakman gerektiğini burada bulabilirsin.",
     img="ex1-result",
     body="""<h2>Elbiseyi neden önce denemeye değer?</h2>
<p>Elbise, tüm işi tek başına yapan bir parçadır. Yaka, bel hizası ya da etek boyu sana uymuyorsa onu dengeleyecek başka bir parça yoktur. Manken fotoğrafında baldır ortasına gelen bir midi, sende baldırın en geniş yerinde bitebilir ya da bileğe değebilir. Sanal kabin, karar vermeden önce genel oranları kendi vücudunda görmeni sağlar.</p>
<h2>Elbiseyi kendi fotoğrafında nasıl denersin?</h2>
<ol>
<li><b>1. adımda tam boy bir fotoğraf yükle.</b> Belin ve bacakların görünecek şekilde, vücudunu saran kıyafetlerle kameraya dönük dur.</li>
<li><b>Elbise görselini mağazadan kaydet.</b> Etek ucu dahil elbisenin tamamının göründüğü, önden çekilmiş ana fotoğrafı seç.</li>
<li><b>2. adımda “Upload”u seç</b> ve o görseli ekle ya da “Browse”a dokunup Fashion Try On'daki “Dresses” kategorisini aç.</li>
<li><b>“Female”, “Male” ya da “None” seç,</b> “Try On Outfit”e dokun ve sonucu mevcut gardırobunla karşılaştır.</li>
</ol>
<p>Bu sayfadaki kırmızı katlı yazlık elbise örneği, kısa ceket ve etek giymiş bir kadının fotoğrafıyla başladı; yani gündelik bir fotoğraftan bambaşka bir silüeti önizleyebilirsin.</p>
<h2>Sonuçta nelere bakmalısın?</h2>
<ol class="checks">
<li><b>Etek boyu</b> Etek ucunun dizine ya da baldırına göre nerede bittiğine bak. Dizin hemen üstü ile hemen altı çok farklı görünür.</li>
<li><b>Bel hizası</b> Göğüs altı, doğal bel ve düşük bel görsel oranlarını değiştirir. Hangisinin bacaklarını daha uzun gösterdiğini gör.</li>
<li><b>Yaka</b> V yaka, kare yaka ve dik yaka yüzü farklı çerçeveler. Her zamanki saç modelinle birlikte değerlendir.</li>
<li><b>Tenine göre renk</b> Canlı kırmızılar, pasteller ve nötr tonlar yüzün yanında çok farklı davranır. Önizleme bunu hızlıca gösterir.</li>
<li><b>Hacim</b> Katlı, pileli ve büzgülü etekler genişlik katar. Bu dengeyi vücudunda sevip sevmediğine karar ver.</li>
</ol>
<h2>Elbise modelleri ve dikkat edilecekler</h2>
<div class="table-scroll"><table>
<tr><th>Elbise modeli</th><th>Yakından bak</th></tr>
<tr><td>Kruvaze elbise</td><td>V'nin derinliği ve bağcığın belde nereye oturduğu</td></tr>
<tr><td>Slip elbise</td><td>Askı genişliği ve verev kesim kumaşın kalçada nasıl kaydığı</td></tr>
<tr><td>Gömlek elbise</td><td>Kemerin yeri ve boyun külotlu çorapsız da işe yarayıp yaramadığı</td></tr>
<tr><td>Katlı ya da yazlık elbise</td><td>Genel hacim ve ilk katın nerede başladığı</td></tr>
<tr><td>Kalem elbise</td><td>Omuzdan etek ucuna düz çizgi; en çok kalıbın oturması önemli</td></tr>
</table></div>
<h2>Sanal deneme neyi söyler, neyi söyleyemez?</h2>
<p>Önizleme modeli, rengi ve oranı gösterir. Sipariş edeceğin bedenin tam ölçülerini bilmez; bu yüzden 38 bedenin fermuarının kapanacağını garanti edemez. Görünümü beğendikten sonra mağazanın beden tablosunu aç, göğüs, bel ve kalça ölçülerinle karşılaştır ve kumaş bilgisini oku: esnek penye, dokuma pamuk ya da satene göre çok daha affedicidir.</p>
<h3>Daha iyi elbise önizlemeleri için hızlı ipuçları</h3>
<ul>
<li>Uzun bir mont giydiğin fotoğraflardan kaçın; bacaklarını ve belini gizler.</li>
<li>Ürün fotoğrafında etek ucu kesilmişse aynı ilandaki başka bir görseli bul.</li>
<li>Aynı elbisenin iki üç rengini “Try Another Outfit” ile art arda dene ve yan yana karşılaştır.</li>
</ul>""",
     faq=[("Herhangi bir online mağazadaki elbiseyi sanal olarak deneyebilir miyim?", "Evet. Ürün fotoğrafını mağazadan kaydet ve uygulamanın 2. adımında yükle. Elbisenin tamamını önden gösteren net bir görsel en gerçekçi sonucu verir."),
          ("Sanal deneme elbisenin olup olmayacağını gösterir mi?", "Hayır. Modeli, rengi ve genel oranları üstünde gösterir; belirli bir bedenin kalıbını göstermez. Bunun için satıcının beden tablosunu ve kendi ölçülerini kullan."),
          ("Elbise denemek için hangi fotoğrafı kullanmalıyım?", "Ayakta ve kameraya dönük, vücudunu saran kıyafetlerle ve eşit ışıkta çekilmiş, bacaklarını ve belini hiçbir şeyin kapatmadığı net bir tam boy fotoğraf."),
          ("Hangi elbise boyunun bana yakıştığını nasıl anlarım?", "Mini, diz boyu ve midi modelleri fotoğrafında önizle ve her etek ucunun bacağında nerede bittiğine bak. Bacağın ince bir noktasında biten boy genellikle en iyi görünür.")],
     related=["dress-silhouettes", "wedding-guest", "skirts"]),

dict(key="shirts-blouses", kind="k1", lang="tr", path="/tr/sanal-deneme/gomlek-bluz/",
     title="Gömlek ve Bluzu Sanal Dene: Fotoğrafında Önizle",
     desc="Gömlek ve bluzları almadan önce kendi fotoğrafında gör. İpek bluz, düğmeli gömlek ve desenli gömleklerde yaka, renk, desen boyutu ve içe sokma için ipuçları.",
     h1="Gömlek ve bluzları sanal olarak dene",
     intro="Gömlek ve bluzlar tam yüzünün yanında durur; bu yüzden renk, yaka ve desen boyutu neredeyse her parçadan daha önemlidir. Kendi fotoğrafında hızlı bir deneme, sipariş vermeden önce hangilerinin sana yakıştığını gösterir.",
     img="ex2-result",
     body="""<h2>Üst giyimde online alışveriş neden kolayca yanlış gider?</h2>
<p>Mankende yumuşak ve şık duran bir bluz, tonu tenine çok yakınsa sende soluk görünebilir. İri bir desen ufak tefek bir vücudu ezebilir, sivri bir yaka yuvarlak bir yüzle çatışabilir. Sanal kabinin görünür kıldığı tam da bu ayrıntılardır; çünkü sonuç gömleği omuzlarında, yüzünün ve saçının yanında gösterir.</p>
<h2>Hazır koleksiyonla dene</h2>
<p>Fashion Try On'da 2. adımda göz atabileceğin bir “Shirts” kategorisi var; içinde “White Silk Blouse”, “Pink Satin Shirt”, “Floral Print Blouse”, “Striped Button-Up”, “Black Formal Shirt” ve “Checkered Shirt” gibi parçalar bulunuyor. Bunlardan birkaçını fotoğrafında denemek, daha alışverişe başlamadan hangi renk ve desenlerin sana uyduğunu öğrenmenin hızlı bir yolu. Belirli bir ürün içinse “Upload”u seç ve mağazanın fotoğrafını ekle.</p>
<p>Bu sayfadaki çiçek desenli bluz örneği tam olarak böyle yapıldı: aynı tam boy fotoğraf, bluzun ürün görseli ve “Try On Outfit”e tek bir dokunuş.</p>
<h2>Her modelde nelere bakmalı?</h2>
<h3>İpek ve saten bluzlar</h3>
<p>Parlak kumaşlar ışığı yansıtır ve dikkat çeker. Parlaklığın nasıl giyeceğine göre şık mı yoksa fazla gösterişli mi durduğunu kontrol et. Fildişi, şampanya ve açık pembe bazı tenlerde ışıldar, bazılarında solar.</p>
<h3>Düğmeli ve çizgili gömlekler</h3>
<p>Yakaya ve çizgilerin yönüne bak. Dikey çizgiler uzun ve ince gösterir; kalın çizgiler daha belirgin bir etki yaratır. Düğme patının vücudunun ortasına nasıl hizalandığına dikkat et.</p>
<h3>Desenli ve çiçekli bluzlar</h3>
<p>Desen boyutu anahtardır. Küçük, sık desenler daha sakin görünür; iri çiçekler dikkat çeker. Desen önizlemede kalabalık görünüyorsa gerçekte daha da kalabalık hissettirir.</p>
<h3>Klasik ve koyu gömlekler</h3>
<p>Siyah ve lacivert gömlekler, saçın ve teninle olan kontrasta göre keskin ya da ağır görünebilir. Koyu bir gömleği aynı fotoğrafta beyaz ya da açık renk bir gömlekle karşılaştır.</p>
<h2>Üst giyim almadan önce kontrol listesi</h2>
<ol class="checks">
<li><b>Yüzündeki renk</b> Bu ton cildini canlı mı yoksa yorgun mu gösteriyor?</li>
<li><b>Yaka ve yaka çizgisi</b> Yüz şeklini ve boyun uzunluğunu dengeliyor mu?</li>
<li><b>Kol boyu</b> Uzun, truvakar ve balon kollar kollarının hatlarını değiştirir.</li>
<li><b>İçeride mi dışarıda mı?</b> Nasıl giyeceğine karar ver ve her zamanki pantolonun ya da eteğinle birlikte düşün.</li>
<li><b>Kumaş notu</b> İlanı oku: transparan kumaşların altına askılı bir atlet gerekebilir.</li>
</ol>
<h2>Beden ayrı bir adımdır</h2>
<p>Önizleme görünümü gösterir, bedeni değil. Gömleklerde önemli ölçüler göğüs, omuz genişliği ve kol boyudur. Bunları markanın tablosuyla karşılaştır; dokuma pamuğun pek esnemediğini, penye ve karışımların ise daha fazla esnediğini unutma.</p>""",
     faq=[("Online bulduğum bir bluzu nasıl sanal olarak denerim?", "Bluzun ürün fotoğrafını kaydet, uygulamayı aç, tam boy fotoğrafını yükle, ardından 2. adımda “Upload”u seçip bluz görselini ekle ve “Try On Outfit”e dokun."),
          ("Hangi bluz renkleri bana yakışır?", "Aynı bluzu iki üç renkte kendi fotoğrafında dene ve her birinin yanında cildinin nasıl göründüğünü karşılaştır. Yüzünü daha aydınlık gösteren ton genellikle doğru olandır."),
          ("Uygulamada yükleme yapmadan deneyebileceğim gömlekler var mı?", "Evet. “Browse” seçeneğinde beyaz ipek bluz, çizgili düğmeli gömlek ve kareli gömlek gibi parçaların bulunduğu bir “Shirts” kategorisi var.")],
     related=["tops-tshirts", "business-casual", "job-interview"]),

dict(key="jackets-coats", kind="k1", lang="tr", path="/tr/sanal-deneme/ceket-mont/",
     title="Ceket ve Montu Sanal Dene: Boyu ve Kesimi Üstünde Gör",
     desc="Ceket ve montları online almadan önce kendi fotoğrafında önizle. Blazer, trençkot, şişme mont ve kısa ceketlerde boy ve omuz çizgisi için kontrol listesi.",
     h1="Ceket ve montları almadan önce dene",
     intro="Dış giyim çoğu zaman sezonun en pahalı alışverişidir ve boyu ile omuz çizgisi tüm silüeti belirler. Bir kaban ya da ceketi kendi fotoğrafında önizlemek, zaten sahip olduğun kıyafetlerin üstünde işe yarayan bir kesim seçmene yardım eder.",
     img="screen-3",
     body="""<h2>Dış giyim neden önizlemeyi hak eder?</h2>
<p>Bir kabanı aylarca neredeyse her şeyin üstüne giyersin; yanlış bir boy ya da oran her gün göze batar. Uzun boylu bir mankende şık duran kısa bir ceket, daha kısa bir vücudu ikiye bölebilir; oversize bir yün kaban ise dar omuzları yutabilir. Parçayı kendi vücudunda görmek, sana yakışmayan kesimleri elemenin en hızlı yoludur.</p>
<h2>Uygulamada ceket nasıl denenir?</h2>
<ol>
<li>1. adımda, vücudunu saran bir üst ve kot gibi ince bir şey giydiğin tam boy bir fotoğraf kullan. Kendi fotoğrafındaki kalın bir mont, yenisini katmanlı ve doğal olmayan gösterir.</li>
<li>2. adımda “Browse”a dokunup “Jackets” kategorisini aç ya da “Upload”u seçip mağazadaki ürün fotoğrafını ekle.</li>
<li>Cinsiyet seçeneğini belirle, “Try On Outfit”e dokun ve aynı fotoğrafta iki farklı boyu karşılaştırmak için “Try Another Outfit”i kullan.</li>
</ol>
<h2>Ceket ve kaban boyları karşılaştırması</h2>
<div class="table-scroll"><table>
<tr><th>Boy</th><th>Nerede biter?</th><th>Neyle iyi gider?</th></tr>
<tr><td>Kısa (crop)</td><td>Doğal belde ya da üstünde</td><td>Yüksek bel pantolonlar, midi etekler, elbiseler</td></tr>
<tr><td>Kalça boyu</td><td>Kalçanın üst kısmı civarında</td><td>Kot, düz paça pantolon, gündelik kombinlerin çoğu</td></tr>
<tr><td>Uyluk ortası</td><td>Uyluğun yarısında</td><td>Dar pantolonlar, diz boyu etekler</td></tr>
<tr><td>Diz boyu</td><td>Dizin hemen üstünde ya da altında</td><td>İş kıyafetleri, elbiseler, kumaş pantolonlar</td></tr>
<tr><td>Uzun ya da maksi</td><td>Baldır ortası ya da daha aşağı</td><td>Bol paça pantolonlar, botlar, uzun elbiseler</td></tr>
</table></div>
<h2>Sonuçta nelere bakmalısın?</h2>
<ol class="checks">
<li><b>Omuz çizgisi</b> Yapılı omuzlar keskin, düşük omuzlar rahat görünür. Hangi havayı istediğine karar ver.</li>
<li><b>Etek ucunun vücudunu kestiği yer</b> Kalçanın ya da uyluğun en geniş yerinde biten bir ceket gözü oraya çeker.</li>
<li><b>Gardırobunla renk uyumu</b> Deve tüyü, siyah, lacivert ve gri çoğu şeyle uyar. Canlı renk bir kaban kombinin kendisi olur.</li>
<li><b>Kapalı ya da açık</b> Pek çok kaban açık giyilir. Önizlemede ön hattı ve yakaları incele.</li>
<li><b>Hacim</b> Şişme montlar ve peluş kabanlar hacim katar; oranların hâlâ dengeli olduğundan emin ol.</li>
</ol>
<h2>Bilmen gereken modeller</h2>
<h3>Trençkot</h3>
<p>Kemer en önemli ayrıntıdır. Belden bağlanınca trençkot vücuda form verir; açık giyilince uzun dikey çizgiler yaratır.</p>
<h3>Kot ve deri ceketler</h3>
<p>Genellikle kalça boyu ya da kısadır. Etek ucunun pantolonunun beliyle nasıl buluştuğuna dikkat et.</p>
<h3>Yün kaban</h3>
<p>Yaka genişliğine ve boyuna göre kabanın uzunluğuna bak. Kısa boylu kişiler çoğu zaman dizin hemen üstünde biten boyları tercih eder.</p>
<h2>Beden ayrı bir karardır</h2>
<p>Sanal deneme modeli gösterir; belirli bir bedenin kazağın üstünde kapanıp kapanmayacağını göstermez. Dış giyimde beden tablosundaki göğüs ve omuz ölçülerine bak ve altına triko giyip giymeyeceğini düşün. Bazı markalar kışlık kabanlarda bir beden büyük almayı önerir; ilan genellikle bunu belirtir.</p>
<h2>Birkaç sezon giyilecek tek bir kaban almak</h2>
<p>Yalnızca bir kaban istiyorsan nötr bir renk, uyluk ortası ile diz arasında bir boy ve altına triko giymeye yer bırakan bir omuz seç. Bu kombinasyon kot, kumaş pantolon ve elbiselerin üstünde işe yarar. Sipariş vermeden önce onu tipik bir kombin giydiğin bir fotoğrafta önizle; böylece etek ucunun ve rengin en sık giydiğin kıyafetlerle uyumlu olup olmadığını görebilirsin.</p>""",
     faq=[("Kabanı sanal olarak deneyebilir miyim?", "Evet. Tam boy fotoğrafını yükle, ardından 2. adımda “Jackets” kategorisine göz at ya da mağazadaki kabanın fotoğrafını yükleyip “Try On Outfit”e dokun."),
          ("Hangi ceket boyu daha çok yakışır?", "Boyuna ve altına ne giydiğine bağlı. Kısa ceketler yüksek bel ve elbiselerle, kalça boyu ceketler çoğu kotla, diz boyu kabanlar şık kombinlerle uyumludur. Fotoğrafında birkaç boyu önizle."),
          ("Yüklediğim fotoğrafta mont giymeli miyim?", "Hayır. Yapay zekanın omuzlarını ve belini görebilmesi için vücudunu saran kıyafetler giy. Fotoğraftaki kalın bir mont, yeni dış giyimi daha az gerçekçi gösterir.")],
     related=["suits-blazers", "knitwear", "city-vacation"]),

dict(key="pants-jeans", kind="k1", lang="tr", path="/tr/sanal-deneme/pantolon-kot/",
     title="Kot ve Pantolonu Sanal Dene: Paça Kesimlerini Karşılaştır",
     desc="Kot ve pantolonları almadan önce fotoğrafında gör. Skinny, düz, bol paça, ispanyol ve barrel kesimleri, bel yüksekliğini ve boyu karşılaştır, sonra tabloya bak.",
     h1="Pantolon ve kotları sanal olarak dene",
     intro="Pantolon ve kotlarda paça kesimi ve bel yüksekliği tüm vücudunun görünümünü değiştirir; düz bir ürün fotoğrafından bunları hayal etmek zordur. Sanal deneme, silüeti kendi bacaklarında gösterir; böylece bel bedenini düşünmeden önce kesimi seçebilirsin.",
     img="screen-3",
     body="""<h2>Pantolonu online almak neden zor?</h2>
<p>Aynı bedendeki iki kot bambaşka görünebilir: biri yüksek bel bol paça, diğeri orta bel skinny. Kesim, bacaklarının daha uzun görünüp görünmeyeceğine, ayakkabılarının görünüp görünmeyeceğine ve üstlerin belde nasıl duracağına karar verir. Kendi fotoğrafında önizleme, önce kesimi daraltmana yardım eder; çoğu kişinin yanıldığı kısım da budur.</p>
<h2>Uygulamayla pantolon nasıl denenir?</h2>
<p>Fashion Try On'da bacaklarının ve ayaklarının net göründüğü tam boy bir fotoğraf yükle; kısa bir elbise ya da vücudu saran bir şort işe yarar, dar bir kot da olur. 2. adımda “Pants” kategorisine göz at ya da düşündüğün pantolonun ürün fotoğrafını yükle. Bacağın paça ucuna kadar tamamını önden gösteren fotoğraflar en iyi sonucu verir.</p>
<h2>Bir bakışta paça kesimleri</h2>
<div class="table-scroll"><table>
<tr><th>Kesim</th><th>Şekil</th><th>Neye bakmalı?</th></tr>
<tr><td>Skinny</td><td>Baştan aşağı bacağa yakın</td><td>Daha uzun ya da bol üstlerle denge</td></tr>
<tr><td>Düz paça</td><td>Kalçadan paçaya aynı genişlik</td><td>Paçanın bileğinde nerede bittiği</td></tr>
<tr><td>Bol paça</td><td>Kalçadan itibaren bol, geniş paça</td><td>Ayakkabının üstündeki boy; belirgin bir belle en iyisi</td></tr>
<tr><td>İspanyol paça / flare</td><td>Uyluk dar, dizden aşağı açılır</td><td>Topukluyla bacağı uzatan etki</td></tr>
<tr><td>Barrel / kavisli</td><td>Dizde yuvarlak, paçada dar</td><td>Dizdeki hacmin vücudunda nasıl durduğu</td></tr>
<tr><td>Havuç (tapered)</td><td>Üstte bol, bilekte dar</td><td>Spor ayakkabıyla uyumlu; kalçadaki hacme dikkat</td></tr>
</table></div>
<h2>Sonuçta nelere bakmalısın?</h2>
<ol class="checks">
<li><b>Bel yüksekliği</b> Yüksek bel bacakları uzatır ve içeri sokulan üstlerle uyumludur; orta ve düşük bel daha rahat bir hava verir.</li>
<li><b>Paça hizası</b> Kısa, bilek boyu ve tam boy, hangi ayakkabıları giyebileceğini değiştirir.</li>
<li><b>Yıkama ve renk</b> Koyu denim daha şık durur; açık ve soluk yıkamalar gündelik görünür ve görsel olarak genişlik katar.</li>
<li><b>Genel denge</b> Bol pantolonlar genellikle vücudu saran üstlerle, dar pantolonlar ise rahat üstlerle en iyi uyumu yakalar.</li>
</ol>
<h2>Beden için yine sayılar gerekir</h2>
<p>Sanal deneme modeli ve oranı gösterir. Beden için doğal belini, kalçanı ve iç bacak boyunu ölç, sonra satıcının tablosuyla karşılaştır. Kumaşa bak: %100 pamuklu sert denim pek esnemez ve giydikçe biraz açılabilir; elastan karışımlar ise formunu korur ve daha yumuşak hissettirir. İki beden arasında kaldıysan yorumlardaki ya da ilandaki kalıp notları genellikle modelin dar gelip gelmediğini söyler.</p>
<h3>İç bacak boyu ipucu</h3>
<p>Çok sevdiğin bir pantolonun iç bacak boyunu ağ dikişinden paça ucuna kadar ölç ve genel bir boy etiketi yerine bunu referans al.</p>
<h2>Her kesime uygun ayakkabı</h2>
<p>Ayakkabılar bir paça kesiminin nasıl algılandığını değiştirir. Bol ve ispanyol paça pantolonlar, altından biraz topuk ya da kalın bir taban görününce en iyi durur; düz paça kotlar loafer'dan bota neredeyse her şeyle uyar; skinny ve havuç kesimler bilek botları ve spor ayakkabılarla iyi gider. En çok hangi ayakkabıyı giyeceğine karar ver, sonra ona uygun boyu seç; babetlerin üstünde yığılan bir paça dağınık, botların üstünde biten kısa bir paça ise yarım kalmış görünebilir.</p>""",
     faq=[("Kotu sanal olarak deneyebilir miyim?", "Evet. Bacaklarının göründüğü tam boy bir fotoğraf yükle, ardından 2. adımda kotun ürün fotoğrafını yükle ya da “Pants” kategorisine göz at ve “Try On Outfit”e dokun."),
          ("Hangi kot kesimi daha çok yakışır?", "Tek bir cevabı yok. Yüksek bel düz ve bol paça kesimler birçok kişide bacağı uzatır, ama oranlarını hangisinin dengelediğini görmek için iki üç kesimi kendi fotoğrafında karşılaştır."),
          ("Online alışverişte kot bedenimi nasıl bulurum?", "Belini, kalçanı ve iç bacak boyunu ölç ve markanın beden tablosuyla karşılaştır. Kumaşın esnekliğine bak ve kalıp notlarını oku; bedenler markaya göre değişir."),
          ("Sanal deneme kotun uzun gelip gelmeyeceğini gösterir mi?", "Modelin kabaca nerede bitecek şekilde tasarlandığını gösterir, bedeninin tam iç bacak boyunu göstermez. İlandaki iç bacak boyunu sahip olduğun bir pantolonla karşılaştır.")],
     related=["how-to-measure-yourself", "weekend-casual", "tops-tshirts"]),

dict(key="skirts", kind="k1", lang="tr", path="/tr/sanal-deneme/etek/",
     title="Eteği Sanal Dene: Mini, Midi, Maksi ve Pileli Etekler",
     desc="Etekleri almadan önce kendi fotoğrafında önizle. Mini, midi ve maksi boyları, A kesim, kalem, pileli ve saten etekleri ve üstüne ne giyileceğini karşılaştır.",
     h1="Eteği sipariş vermeden önce dene",
     intro="Etek boyu ve kesimi oranlarını neredeyse her seçimden daha çok değiştirir; birkaç santim bile büyük fark yaratabilir. Etekleri kendi fotoğrafında önizlemek, hangi boy ve hacimlerin sana yakıştığını gösterir.",
     img="ex1-result",
     body="""<h2>İlk karar boy</h2>
<p>Etek pişmanlıklarının çoğu boydan kaynaklanır. Dizin hemen altına gelen bir midi, baldır ortasında biten bir mididen bambaşka görünür; maksi bir etek ise vücudunu uzatabilir ya da onu bastırabilir. Sonuç kendi vücudunda oluşturulduğu için sanal deneme, etek ucunun dizine ve bileğine göre nerede bittiği konusunda gerçekçi bir fikir verir.</p>
<h2>Etek nasıl denenir?</h2>
<ol>
<li>Bacaklarının göründüğü tam boy bir fotoğraf yükle: dar bir pantolon ya da kısa bir elbise iyi sonuç verir.</li>
<li>Eteğin ürün fotoğrafını kaydet. Mağaza tüm bir kombini gösteriyorsa yapay zeka genellikle tüm görünümü kullanır; bu yüzden eteği en iyi gösteren görseli seç.</li>
<li>Fashion Try On'un 2. adımında yükle, cinsiyet seçeneğini belirle ve “Try On Outfit”e dokun.</li>
</ol>
<p>Bu sayfadaki kırmızı elbise örneği, pembe kısa ceket ve mini etek giymiş bir kadının fotoğrafıyla başladı; başlangıç kıyafetinin yenisiyle uyuşması gerekmediğini hatırlatan güzel bir örnek.</p>
<h2>Etek kesimleri ve dikkat edilecekler</h2>
<div class="table-scroll"><table>
<tr><th>Kesim</th><th>Önizlemede bak</th></tr>
<tr><td>A kesim</td><td>Belden ne kadar açıldığı; çoğu vücuda kolay uyan bir kesim</td></tr>
<tr><td>Kalem</td><td>Düz ve vücuda yakın çizgi; boy dizde ya da hemen altında</td></tr>
<tr><td>Pileli</td><td>Pli genişliği ve kalça çevresindeki hacim</td></tr>
<tr><td>Saten / verev kesim</td><td>Kumaşın kalçada nasıl kaydığı ve hareket ettiği</td></tr>
<tr><td>Kruvaze</td><td>Bindirmenin nerede açıldığı ve bağcığın yeri</td></tr>
<tr><td>Katlı</td><td>Genel genişlik ve katların nerede başladığı</td></tr>
<tr><td>Kot mini</td><td>Bel yüksekliği ve boy; külotlu çorapla ya da çıplak bacakla</td></tr>
</table></div>
<h2>Üst kısmı dengelemek</h2>
<ul>
<li><b>Bol etekler</b> vücudu saran ya da içeri sokulmuş bir üstle en derli toplu görünür.</li>
<li><b>Kalem ve saten etekler</b> rahat bir triko ya da yarısı içeri sokulmuş oversize bir gömlekle iyi gider.</li>
<li><b>Maksi etekler</b> beli gösteren kısa bir ceket ya da crop triko ile bilinçli bir görünüm kazanır.</li>
<li><b>Mini etekler</b> genellikle uzun kollar, bir blazer ya da kalın bir trikoyla dengelenir.</li>
</ul>
<h2>Almadan önce kontrol listesi</h2>
<ol class="checks">
<li><b>Etek ucu</b> Bacağın ince bir noktasında biten bir boy hedefle: dizin üstü, hemen altı ya da baldırın alt kısmı.</li>
<li><b>Bel yüksekliği</b> Yüksek bel etekler bacakları uzatır; düşük bel olanlar daha rahat bir hava verir.</li>
<li><b>Kumaş ağırlığı</b> Ağır kumaşlar A kesimi korur; hafif olanlar salınır ve vücuda yapışır.</li>
<li><b>Astar</b> Açık renkler ve ince kumaşlar için içlik gerekebilir; ilan genellikle belirtir.</li>
<li><b>Ayakkabı</b> Babet, bot ya da topuklu giyeceğini düşün; ideal boy buna göre değişir.</li>
</ol>
<h2>Beden hakkında</h2>
<p>Sanal deneme modeli gösterir. Beden için doğal belini ve kalçanı ölç, markanın boyu nereden ölçtüğüne bak (genellikle bel bandından aşağı). Lastikli beller affedicidir; fermuarlı dokuma etekler doğru bir bel ölçüsü ister.</p>
<h2>Mevsimden mevsime etekler</h2>
<p>Midi etek alabileceğin en çok yönlü parçalardan biridir. Yazın sandalet ve tişörtle, sonbaharda triko ve bilek botuyla, kışın külotlu çorap, uzun çizme ve uzun kabanla giyilir. Bütün yıl giyeceğin bir etek istiyorsan orta ağırlıkta bir kumaş ve nötr ya da koyu bir renk seç.</p>""",
     faq=[("Eteği sanal olarak deneyebilir miyim?", "Evet. Tam boy fotoğrafını yükle, ardından 2. adımda eteğin ürün fotoğrafını yükle ve “Try On Outfit”e dokun. Bacaklarının göründüğü bir fotoğraf kullan."),
          ("Hangi etek boyu daha çok yakışır?", "Bacağın ince bir noktasında, dizin hemen üstünde ya da altında veya baldırın alt kısmında biten bir etek ucu genellikle en iyi görünür. Boyları kendi fotoğrafında karşılaştır."),
          ("Midi eteğin üstüne ne giyilir?", "Vücudu saran ya da içeri sokulmuş bir üst beli görünür kılar. Kısa trikolar, body'ler ve içeri sokulmuş gömlekler işe yarar; serin havalarda kısa bir ceket de yardımcı olur.")],
     related=["dress-silhouettes", "date-night", "knitwear"]),

dict(key="knitwear", kind="k1", lang="tr", path="/tr/sanal-deneme/kazak-triko/",
     title="Kazak ve Trikoyu Sanal Dene: Hırka, Bisiklet Yaka, Süveter",
     desc="Kazak ve hırkaları online almadan önce kendi fotoğrafında dene. Yaka, boy, kalın ya da ince örgü ve rengi kontrol et, ardından kumaş etiketini oku.",
     h1="Kazak ve trikoları sanal olarak dene",
     intro="Trikolar, ipliğin kalınlığına ve boyuna göre şekil olarak çok değişir; mankende rahat ve sıcak görünen bir kazak sende kutu gibi durabilir. Kendi fotoğrafında hızlı bir önizleme, doğru kalınlığı ve kesimi seçmene yardım eder.",
     img="ex3-result",
     body="""<h2>Trikoyu değerlendirmeyi zorlaştıran ne?</h2>
<p>Kazaklar düz serilmiş, katlanmış ya da arkadan mandallarla toplanmış mankenlerde fotoğraflanır. Gerçekte kalın burgulu bir örgü belirgin bir hacim katar, kısa bir hırka tam belinde biter, uzun bir tunik kazak ise kalçalarını örter. Kendi fotoğrafında deneme, gerçekten elde edeceğin hacmi ve boyu gösterir; triko hayal kırıklıklarının çoğu da buradan gelir.</p>
<h2>Kazak nasıl önizlenir?</h2>
<p>Yapay zekanın omuzlarını ve belini net görmesi için vücudunu saran bir üstle tam boy bir fotoğraf yükle. Sonra kazağın fotoğrafını mağazadan kaydet ve Fashion Try On'un 2. adımında yükle. Kazağın önden gösterildiği, bele bağlanmamış ya da bir kabanın altında gizlenmemiş bir görsel seç.</p>
<h2>Triko modelleri karşılaştırması</h2>
<div class="table-scroll"><table>
<tr><th>Model</th><th>Neye bak?</th><th>Neyle giy?</th></tr>
<tr><td>Bisiklet yaka</td><td>Omuz dikişi ve gövde boyu</td><td>Altına gömlek, kot, etek</td></tr>
<tr><td>V yaka</td><td>V'nin derinliği</td><td>Yakalı gömlekler, kumaş pantolonlar</td></tr>
<tr><td>Balıkçı yaka</td><td>Yaka yüksekliğinin yüzünle uyumu</td><td>Blazer, kaban, dar etekler</td></tr>
<tr><td>Hırka</td><td>Boy ve açık mı düğmeli mi giyeceğin</td><td>Elbiseler, tişörtler, kot</td></tr>
<tr><td>Crop triko</td><td>Pantolon beliyle nerede buluştuğu</td><td>Yüksek bel pantolonlar ve midi etekler</td></tr>
<tr><td>Süveter</td><td>Kol oyuntusunun derinliği ve boy</td><td>Gömlekler ve bluzlar</td></tr>
</table></div>
<h2>Triko için kontrol listesi</h2>
<ol class="checks">
<li><b>Örgü kalınlığı</b> Kalın örgüler hacim katar; ince örgüler düz durur ve ceketlerin altına katmanlanır.</li>
<li><b>Boy</b> İçeri mi sokacağına, yarısını mı sokacağına yoksa dışarıda mı bırakacağına karar ver ve buna izin veren boyu seç.</li>
<li><b>Omuz</b> Düşük omuzlu kazaklar rahat, takma kollu olanlar kabanın altında daha düzgün görünür.</li>
<li><b>Yüzün yanındaki renk</b> Trikolar genellikle boynun yukarısına kadar çıkar; ton, bluzdaki kadar önemlidir.</li>
<li><b>Lif</b> Yün, kaşmir, pamuk ve akrilik farklı hissettirir ve farklı yıkanır. Almadan önce etiketi oku.</li>
</ol>
<h2>Denenecek katmanlama fikirleri</h2>
<ul>
<li>Yakası görünen beyaz bir gömleğin üstüne ince merinos bisiklet yaka.</li>
<li>Yumuşak ve rahat bir kombin için saten bir elbisenin üstüne uzun hırka.</li>
<li>Beli görünür tutmak için bol paça pantolonla kısa burgulu triko.</li>
<li>Şık bir kış iş görünümü için blazerin altına balıkçı yaka.</li>
</ul>
<h2>Kalıp ve kumaş hakkında</h2>
<p>Önizleme görünümü gösterir, bir bedenin tam kalıbını göstermez. Triko bedenleri çok değişkendir: bazı markalar oversize modeller tasarlar, bazıları vücuda yakın keser. Beden tablosundaki göğüs genişliğine ve gövde boyuna bak, bunları sahip olduğun bir kazağı düz serip ölçerek karşılaştır ve doğal liflerin giydikçe biraz gevşeyebileceğini unutma.</p>
<h3>Triko bakımı</h3>
<p>Omuzlar esnemesin diye kazakları askıya asmak yerine katla. Yün ve kaşmiri nazikçe ya da elde yıka, tüylenme için tiftik tarağı kullan.</p>
<p>Fotoğrafında iki kazağı karşılaştırırken kombinin geri kalanını da düşün: kalın bir örgü daha ince bir alt ister, ince bir triko ise neredeyse her pantolon ya da etekle uyar.</p>""",
     faq=[("Kazağı online deneyebilir miyim?", "Evet. Tam boy fotoğrafını yükle, ardından uygulamanın 2. adımında kazağın ürün görselini yükle ve üstünde görmek için “Try On Outfit”e dokun."),
          ("Oversize bir kazağın bana yakışıp yakışmayacağını nasıl anlarım?", "Fotoğrafında önizle ve etek ucunun ve omuz dikişlerinin nerede bittiğine bak. Kazak belini tamamen gizliyorsa dar bir pantolon ya da kısa bir etekle dengele."),
          ("Kazak nasıl oturmalı?", "Modele bağlı, ama omuz dikişi tasarımın öngördüğü yerde olmalı, kollar bileğe ulaşmalı ve gövde boyu içeri sokma ya da katmanlama planına uygun olmalı.")],
     related=["jackets-coats", "weekend-casual", "tops-tshirts"]),

dict(key="tops-tshirts", kind="k1", lang="tr", path="/tr/sanal-deneme/tisort-ust/",
     title="Tişört ve Bluzu Sanal Dene: Askılı, Crop Top, Basic Tişört",
     desc="Üstleri ve tişörtleri almadan önce kendi fotoğrafında gör. Askılı bluz, balon kollu bluz, crop top ve tişörtlerde yaka, kol, boy ve rengi karşılaştır.",
     h1="Üst ve tişörtleri sanal olarak dene",
     intro="Basit üstleri almak kolay görünür, ama kol şekli, yaka ve boy gibi küçük ayrıntılar gardırobunla uyumlu olup olmayacaklarını belirler. Kendi fotoğrafında deneme, bu ayrıntıları saniyeler içinde üstünde gösterir.",
     img="ex3-result",
     body="""<h2>Küçük ayrıntılar, büyük fark</h2>
<p>Biraz daha geniş yakalı bir tişört, ince askılı bir atlet ya da balon kollu bir bluz omuzlarını ve oranlarını belirgin şekilde değiştirebilir. Ürün fotoğrafları tek bir vücut tipinde çekildiği için bunu nadiren net gösterir. Bu sayfadaki sarı çiçekli balon kollu bluz iyi bir örnek: başlangıç fotoğrafı sade sarı bir askılı bluzdu ve sonuç, kolların ve desenin tüm görünümü nasıl değiştirdiğini gösteriyor.</p>
<h2>Üst nasıl denenir?</h2>
<ol>
<li>Kameraya dönük olduğun tam boy bir fotoğraf yükle; kollarını vücudundan hafifçe ayırmak kolların doğal görünmesine yardım eder.</li>
<li>2. adımda üstün ürün fotoğrafını yükle ya da bluz ve gömlekler için Fashion Try On'daki “Shirts” kategorisine göz at.</li>
<li>“Try On Outfit”e dokun, ardından aynı fotoğrafta ikinci bir üstü karşılaştırmak için “Try Another Outfit”i kullan.</li>
</ol>
<h2>Modele göre nelere bakmalı?</h2>
<h3>Tişörtler</h3>
<p>Bisiklet yakalar uzun boyunlara ve dar omuzlara yakışır; V yakalar boynu uzatır ve yüzü açar. Kol boyuna bak: üst kolun en geniş yerinde biten bir kol dikkati oraya çeker, biraz daha uzun ya da kısa olanı daha derli toplu görünür.</p>
<h3>Askılı bluzlar ve atletler</h3>
<p>Askı genişliği ve yaka yüksekliği önemlidir. İnce askılar zarif, geniş askılar daha sportif görünür ve sütyen askılarını gizler.</p>
<h3>Balon kollu ve iddialı üstler</h3>
<p>Omuzdaki hacim beli daha ince gösterir ama üst kısma genişlik katar. Her zamanki pantolonlarınla bu dengeyi sevip sevmediğine bak.</p>
<h3>Crop toplar</h3>
<p>Etek ucunun pantolon beline göre nerede bittiğine bak. Çoğu crop top yüksek bel altlarla en iyi sonucu verir.</p>
<h2>Hızlı karşılaştırma</h2>
<div class="table-scroll"><table>
<tr><th>Üst</th><th>Neyle iyi gider?</th></tr>
<tr><td>Vücudu saran tişört</td><td>Bol paça pantolonlar, A kesim etekler, blazerlar</td></tr>
<tr><td>Kutu kesim tişört</td><td>Dar kotlar, saten etekler, yarısı pantolonun içine sokulmuş</td></tr>
<tr><td>Askılı bluz</td><td>Hırkalar, keten pantolonlar, midi etekler</td></tr>
<tr><td>Balon kollu bluz</td><td>Düz paça kotlar, sade etekler</td></tr>
<tr><td>Crop top</td><td>Yüksek bel kotlar ve etekler</td></tr>
</table></div>
<h2>Almadan önce kontrol listesi</h2>
<ol class="checks">
<li><b>Yaka</b> Yüzünü ve omuzlarını dengeliyor mu?</li>
<li><b>Kol</b> Kol şekli kollarına yakışıyor mu?</li>
<li><b>Boy</b> İçeri sokabilir misin, yoksa dışarıda güzel mi duracak?</li>
<li><b>Renk ve desen</b> Ton yüzünün yanında işe yarıyor mu?</li>
<li><b>Kumaş</b> İnce penye vücuda yapışabilir; daha kalın pamuk formunu korur. İlana bak.</li>
</ol>
<p>Sanal deneme bir üstün sende nasıl göründüğünü gösterir, belirli bir bedenin nasıl oturacağını değil. Basic parçalar için sevdiğin bir tişörtü düz serip göğüs genişliğini ölç ve markanın ölçüleriyle karşılaştır.</p>
<h2>Küçük bir basic parça seti oluşturmak</h2>
<p>Birkaç üst, kombinlerin çoğunu karşılar: bir beyaz ve bir siyah tişört, çizgili uzun kollu bir tişört, katmanlama için bir askılı bluz ve bir desenli ya da iddialı üst. Altlarınla uyumlu renkler seçersen bunları sahip olduğun neredeyse her şeyle kombinleyebilirsin. Her basic parçayı kendi fotoğrafında birkaç tonda önizlemek, sana en çok yakışan beyazı, griyi ya da siyahı bulmanın hızlı bir yoludur.</p>""",
     faq=[("Tişörtü sanal olarak deneyebilir miyim?", "Evet. Fotoğrafını yükle, ardından 2. adımda tişörtün ürün fotoğrafını yükle ve “Try On Outfit”e dokun. Tişörtün önden görünümü en iyi sonucu verir."),
          ("Hangi yaka bana yakışır?", "V yakalar boynu uzatır ve yuvarlak yüzlere yakışır, bisiklet yakalar uzun boyunları dengeler, kare yakalar köprücük kemiklerini çerçeveler. Karşılaştırmak için iki yakayı fotoğrafında dene."),
          ("Crop top herkese yakışır mı?", "Crop toplar, etek ucuyla buluşan yüksek bel altlarla en kolay görünür. Fotoğrafında önizlemek belde tam olarak ne kadarının göründüğünü gösterir.")],
     related=["shirts-blouses", "weekend-casual", "pants-jeans"]),

dict(key="suits-blazers", kind="k1", lang="tr", path="/tr/sanal-deneme/takim-elbise-blazer/",
     title="Takım Elbise ve Blazer Ceketi Sanal Dene: Kadın ve Erkek",
     desc="Takım elbise ve blazerları almadan önce fotoğrafında önizle. Erkek ve kadın terziliğinde yaka, düğme, boy, renk ve kalıp ipuçları, beden önerileriyle.",
     h1="Takım elbise ve blazerları sanal olarak dene",
     intro="Terzilik affetmez: omuz çizgisi, ceket boyu ve yaka genişliği bir takımın şık mı yoksa ödünç alınmış gibi mi durduğunu belirler. Bir takımı ya da blazerı kendi fotoğrafında önizlemek, bedenle uğraşmadan önce modeli ve rengi seçmene yardım eder.",
     img="screen-3",
     body="""<h2>Terzilik ürünlerini neden önizlemeli?</h2>
<p>Takım elbise ve blazerlar çoğu zaman iş görüşmeleri, düğünler ve iş için alınır; iade edip yeniden sipariş vermeye pek zaman kalmaz. Sanal deneme modeli kendi vücudunda gösterir: kruvaze bir ceketin fazla ağır durup durmadığını, antrasitin laciverte göre daha iyi olup olmadığını ya da uzun bir kadın blazerının boyuna yakışıp yakışmadığını. Prova yerine geçmez ama ne sipariş edeceğine karar vermene yardım eder.</p>
<h2>Takım elbise ya da blazer nasıl denenir?</h2>
<ol>
<li>Vücudunu saran bir gömlek ya da tişörtle, dik durduğun ve kollarının iki yanında serbest durduğu tam boy bir fotoğraf yükle.</li>
<li>Takımın fotoğrafını satıcıdan kaydet; mümkünse ceketin düğmeli olduğu önden görünüm.</li>
<li>Fashion Try On'un 2. adımında yükle, “Male”, “Female” ya da “None” seç ve “Try On Outfit”e dokun. “Jackets” kategorisine de göz atabilirsin.</li>
</ol>
<h2>Karşılaştırılacak model ayrıntıları</h2>
<div class="table-scroll"><table>
<tr><th>Ayrıntı</th><th>Seçenekler</th><th>Etkisi</th></tr>
<tr><td>Düğmeler</td><td>Tek, iki düğme, kruvaze</td><td>İki düğme klasiktir; kruvaze genişlik ve resmiyet katar</td></tr>
<tr><td>Yakalar</td><td>Çentik, sivri (kırlangıç), şal</td><td>Çentik gündelik, sivri daha keskin, şal yaka akşam içindir</td></tr>
<tr><td>Boy</td><td>Kısa, standart, uzun</td><td>Uzun blazerlar pantolon ve elbiselere, kısa olanlar yüksek bele yakışır</td></tr>
<tr><td>Renk</td><td>Lacivert, antrasit, siyah, bej, desenler</td><td>Lacivert ve antrasit en çok yönlü renklerdir</td></tr>
<tr><td>Pantolon</td><td>Dar, düz, bol</td><td>Tüm silüeti değiştirir; ayakkabılarına göre seç</td></tr>
</table></div>
<h2>Erkekler için</h2>
<p>Omuz dikişinin doğal omzunda oturduğu ve pantolonun arka kısmını örtecek kadar uzun bir ceket ara. Önizlemede yaka genişliğinin yapına oranlı görünüp görünmediğine bak: ince yakalar ince yapılara, orta genişlikteki yakalar çoğu kişiye yakışır. Altına giyilen beyaz ya da açık mavi bir gömlek, takım renkleri arasında en tarafsız karşılaştırmayı sağlar.</p>
<h2>Kadınlar için</h2>
<p>Kadın blazerları vücudu saran ve belden daraltılmış modellerden rahat ve oversize modellere kadar uzanır. Vücudu saran bir blazer elbiselerin üstünde ve dar pantolonlarla işe yarar; oversize bir blazer düz paça kot ve sade bir tişörtle iyi gider. Etek ucunun nerede bittiğine bak: kalçada biten bir blazer kombinlemesi en kolay olandır, uzun bir blazer ise dar ya da bol paça pantolonla en iyi görünür.</p>
<h2>Sipariş öncesi kontrol listesi</h2>
<ol class="checks">
<li><b>Omuzlar</b> Omuzlar pek tadil edilemez; zaten doğru oturan modeli seç.</li>
<li><b>Boy</b> Ceket boyunun boyuna ve giyeceğin pantolona uygun olduğundan emin ol.</li>
<li><b>Renk</b> İki rengi aynı fotoğrafta “Try Another Outfit” ile karşılaştır.</li>
<li><b>Kumaş</b> Yün nefes alır ve güzel düşer; polyester karışımlar daha çok parlar ve farklı kırışır.</li>
<li><b>Tadilat bütçesi</b> Kol ve paça boyları kolayca ayarlanır; bunu hesaba kat.</li>
</ol>
<h2>Beden hakkında</h2>
<p>Önizleme modeli ve rengi gösterir, bir bedenin kalıbını göstermez. Erkek ceketleri göğüs ölçüsüne göre, kadın ceketleri göğüs ölçüsüne ya da standart elbise bedenine göre bedenlenir. Ölçünü al, markanın tablosuyla karşılaştır ve takımlarda “drop” değerine (ceket ile pantolon bedeni arasındaki fark) bak.</p>""",
     faq=[("Takım elbiseyi sanal olarak deneyebilir miyim?", "Evet. Tam boy fotoğrafını yükle, ardından 2. adımda takımın ürün fotoğrafını yükle, “Male”, “Female” ya da “None” seç ve modeli üstünde görmek için “Try On Outfit”e dokun."),
          ("En çok yönlü takım elbise rengi hangisi?", "İş, mülakat ve düğün için en çok yönlü renkler lacivert ve antrasittir. Hangisinin ten rengine yakıştığını görmek için ikisini de fotoğrafında önizle."),
          ("Blazer omuzlarda nasıl oturmalı?", "Omuz dikişi, çökme ya da taşma olmadan doğal omzunda bitmeli. Omuzları tadil etmek zordur; bu yüzden önce buna göre seç."),
          ("Erkekler takım elbise için sanal kabini kullanabilir mi?", "Evet. 3. adımda “Male”i seç ve takımın fotoğrafını yükle. Fotoğraf ipuçları için erkekler için sanal kabin rehberine göz at.")],
     related=["mens-virtual-try-on", "job-interview", "business-casual"]),

dict(key="wedding-guest", kind="k2", lang="tr", path="/tr/kombinler/dugun-davetlisi/",
     title="Düğün Davetlisi Kombin Önerileri: Kıyafet Kuralı ve Mevsime Göre",
     desc="Black tie, kokteyl, yarı resmi, bahçe ve plaj düğünleri için davetli kombin önerileri, kaçınılacak renkler ve elbiseyi önce fotoğrafında denemenin yolu.",
     h1="Düğün davetlisi kombin önerileri",
     intro="Doğru düğün davetlisi kombini, davetiyedeki kıyafet kuralıyla başlar, ardından mevsim ve mekân gelir. Seçenekleri daraltmak için bu rehberi kullan, sonra sipariş vermeden önce favorilerini kendi fotoğrafında önizle.",
     img="ex1-result",
     body="""<h2>Kıyafet kuralıyla başla</h2>
<div class="table-scroll"><table>
<tr><th>Kıyafet kuralı</th><th>Kadın</th><th>Erkek</th></tr>
<tr><td>Black tie</td><td>Uzun abiye ya da çok şık bir tulum</td><td>Smokin ya da “black tie optional” ise koyu renk takım</td></tr>
<tr><td>Resmi / kokteyl</td><td>Diz boyu ile midi arası kokteyl elbisesi, şık alt-üst kombin</td><td>Koyu renk takım ve kravat</td></tr>
<tr><td>Yarı resmi</td><td>Midi elbise, etek ve bluz, kumaş tulum</td><td>Takım, kravat isteğe bağlı ya da blazer ve kumaş pantolon</td></tr>
<tr><td>Bahçe / gündüz</td><td>Çiçekli ya da pastel midi elbise, kalın topuk ya da babet</td><td>Açık renk takım ya da chino ve blazer</td></tr>
<tr><td>Gündelik</td><td>Yazlık elbise, şık alt-üst kombin</td><td>Chino, gömlek, isteğe bağlı blazer</td></tr>
</table></div>
<p>Davetiyede kıyafet kuralı yoksa mekâna ve saate bak: bir otelde akşam yapılan tören genellikle kokteyl kıyafeti demektir, bir bağ evinde öğleden sonra yapılan düğün ise yarı resmi bir kombine işaret eder.</p>
<h2>İki kez düşünülecek renkler</h2>
<ul>
<li><b>Beyaz, kırık beyaz ve krem</b> geleneksel olarak geline aittir. Fotoğraflarda beyaz görünebilecek elbiselerden kaçın.</li>
<li><b>Baştan aşağı siyah</b> bugün birçok akşam düğününde sorun değildir, ama kültürü ve aileyi göz önünde bulundur; bazıları hâlâ kasvetli bulabilir.</li>
<li><b>Kırmızı</b> bazı geleneklerde kutlama rengidir, bazılarında ise fazla dikkat çekicidir. Emin değilsen sor.</li>
<li>Çift davetliler için bir renk paleti paylaştıysa ona uy.</li>
</ul>
<h2>Mevsime göre kombin fikirleri</h2>
<h3>İlkbahar ve yaz</h3>
<p>Çiçekli midi elbiseler, canlı renklerde katlı yazlık elbiseler, akışkan şifon ve açık gri ya da bej keten karışımlı takımlar. Akşam için hafif bir katman yanına al.</p>
<h3>Sonbahar ve kış</h3>
<p>Zümrüt yeşili, bordo ve lacivert gibi mücevher tonlarında kadife, saten ve krep. Uzun kollar, şık bir kaban ve dış mekân fotoğrafları için kapalı ayakkabılar.</p>
<h3>Plaj ya da uzak mekân</h3>
<p>Nefes alan kumaşlar, daha kısa etek boyları ya da rahat maksiler, kuma gömülmeyecek düz sandaletler ya da dolgu topuklar. Erkekler kravatı atlayıp keten bir takım giyebilir.</p>
<h2>Kısa listeni kendi üstünde dene</h2>
<p>Düğün kıyafetleri genellikle tarihe yakın online alınır; bu yüzden modeli ilk seferde doğru seçmek önemlidir. Beğendiğin iki üç elbisenin ya da takımın ürün fotoğraflarını kaydet, sonra her birini aynı tam boy fotoğrafla Fashion Try On'un 2. adımında yükle. Rengi, boyu ve yakayı yan yana karşılaştır; bu sayfadaki kırmızı katlı elbise tek bir yüklemeyle elde edilmiş gerçek bir sonuç. Favorini belirleyince beden tablosuna dikkatle bak ve gerekirse değiştirebileceğin kadar erken sipariş ver.</p>
<h2>Son kontrol listesi</h2>
<ol class="checks">
<li><b>Kıyafet kuralına uygun</b> Boy ve resmiyet davetiyeye uyuyor.</li>
<li><b>Gelin renkleri yok</b> Fotoğraflarda beyaz görünebilecek hiçbir şey yok.</li>
<li><b>Saatlerce rahat</b> İçinde oturabiliyor, dans edebiliyor ve yemek yiyebiliyorsun.</li>
<li><b>Mekâna uygun ayakkabı</b> Çim, kum ve parke taşları için kalın topuk ya da babet gerekir.</li>
<li><b>Bir katman</b> Serin akşamlar ve ibadethaneler için bir şal, blazer ya da kaban.</li>
</ol>
<h2>Aksesuarlar ve ekstralar</h2>
<p>Küçük bir clutch ya da çapraz çanta, içinde dans edebileceğin rahat ayakkabılar ve bir şal ya da hafif ceket çoğu düğünü karşılar. Erkekler düğün paletinden bir rengi yakalayan bir mendil ya da kravat ekleyebilir. Takıları kombinle orantılı tut: iddialı bir elbise pek ek istemez, sade bir elbise ise dikkat çekici küpeleri taşıyabilir.</p>""",
     faq=[("Düğüne davetli olarak ne giymeliyim?", "Davetiyedeki kıyafet kuralına uy. Çoğu düğün için midi ya da diz boyu bir elbise, şık bir alt-üst kombin veya takım elbise uygundur. Beyazdan ve çiftle yarışacak her şeyden kaçın."),
          ("Düğüne siyah giyilir mi?", "Birçok akşam ve resmi düğünde evet, özellikle renkli bir aksesuar ya da takıyla. Gündüz ya da geleneksel düğünlerde çifte danış veya başka bir koyu ton seç."),
          ("Düğünde kokteyl kıyafeti ne demek?", "Kadınlar için diz boyu ile midi arası bir elbise ya da şık bir alt-üst kombin; erkekler için koyu renk takım ve kravat. Uzun abiyeler genellikle gerekenden fazlasıdır."),
          ("Düğün elbisesini almadan önce üstümde nasıl görebilirim?", "Rengi ve modeli üstünde önizlemek için Fashion Try On gibi bir sanal kabin uygulamasına tam boy fotoğrafını ve elbisenin ürün görselini yükle, ardından mağazanın beden tablosuna bak.")],
     related=["dresses", "dress-silhouettes", "suits-blazers"]),

dict(key="job-interview", kind="k2", lang="tr", path="/tr/kombinler/is-gorusmesi/",
     title="İş Görüşmesine Ne Giyilir? Sektöre Göre Mülakat Kombinleri",
     desc="Kurumsal, business casual, yaratıcı ve rahat iş yerlerinde iş görüşmesine ne giyilir; kadın ve erkek için öneriler ve mülakat öncesi kıyafet kontrol listesi.",
     h1="İş görüşmesine ne giyilir?",
     intro="İyi bir mülakat kombini şirketin kıyafet kuralına uyar, bir adım daha şıktır ve kıyafetlerini unutmanı sağlar. İşte nasıl karar vereceğin, farklı sektörler için kombin fikirleri ve bir gün öncesi için kontrol listesi.",
     img="ex2-result",
     body="""<h2>Kıyafet kuralını araştır</h2>
<p>Şirketin web sitesine, sosyal medya hesaplarına ve ekip fotoğraflarına bak ya da işe alım uzmanına çalışanların genelde ne giydiğini sor. Sonra gündelik ofisten biraz daha resmi giyin. Oraya ait gibi görünmek istersin, hem de iyi bir gününde.</p>
<h2>İş yerine göre kombinler</h2>
<div class="table-scroll"><table>
<tr><th>İş yeri</th><th>Kadın</th><th>Erkek</th></tr>
<tr><td>Kurumsal (hukuk, finans, danışmanlık)</td><td>Takım ya da takım pantolon veya etekli blazer, ipek ya da pamuklu bluz, kapalı ayakkabı</td><td>Lacivert ya da antrasit takım, beyaz ya da açık mavi gömlek, kravat, deri ayakkabı</td></tr>
<tr><td>Business casual (çoğu ofis)</td><td>Kumaş pantolonla blazer, kalem elbise, triko ve midi etek</td><td>Blazer, chino ya da yün pantolon, yakalı gömlek, kravatsız</td></tr>
<tr><td>Yaratıcı (tasarım, medya)</td><td>Tek bir kişisel öğe içeren şık alt-üst: bir desen, renk ya da ilginç bir ayakkabı</td><td>Astarsız blazer, kaliteli triko ya da gömlek, kültür izin veriyorsa koyu kot</td></tr>
<tr><td>Girişim / teknoloji</td><td>Şık bluz ya da triko, temiz pantolon ya da koyu kot</td><td>Temiz gömlek ya da ince triko, chino, sade spor ayakkabı ya da loafer</td></tr>
<tr><td>Perakende, hizmet, zanaat</td><td>Düzgün, pratik, markanın tarzına yakın</td><td>Yakalı gömlek, temiz pantolon, boyanmış ayakkabı</td></tr>
</table></div>
<h2>Renkler ve ayrıntılar</h2>
<ul>
<li><b>Lacivert, antrasit, gri ve siyah</b> sakin ve profesyonel görünür. Beyaz ya da açık mavi bir gömlek veya bluz güvenli bir temeldir.</li>
<li><b>Tek bir vurgu</b> yeterlidir: renkli bir bluz, desenli bir kravat ya da sade bir kolye.</li>
<li><b>Kaçın:</b> bağıran desenler, çok kısa etekler, derin yakalar ve sürekli düzelttiğin her şey.</li>
<li><b>Online mülakatlarda</b> yalnızca üst kısmın görünür: arka planla kontrast oluşturan düz bir renk seç ve kamerada titreyebilen ince çizgilerden ya da küçük karelerden uzak dur.</li>
</ul>
<h2>Kombini o günden önce önizle</h2>
<p>Yeni bir şey alacaksan erken sipariş ver. Ondan önce birkaç blazerın ya da bluzun ürün fotoğrafını kaydedip kendi tam boy fotoğrafınla Fashion Try On'un 2. adımında yükleyebilirsin. Hazır “Shirts” koleksiyonunda “White Silk Blouse”, “Striped Button-Up” ve “Black Formal Shirt” gibi mülakata uygun seçenekler de var; böylece birkaç yakayı ve rengi dakikalar içinde üstünde karşılaştırabilirsin.</p>
<h2>Bir gece önce kontrol listesi</h2>
<ol class="checks">
<li><b>Her şeyi birlikte dene</b> Ayakkabı, kemer ve taşıyacağın çanta dahil.</li>
<li><b>İçinde otur</b> Etek, pantolon ve düğmelerin otururken nasıl durduğunu kontrol et.</li>
<li><b>Buharla ya da ütüle</b> ve sarkan iplik ya da tüy olup olmadığına bak.</li>
<li><b>Ayakkabıları boya</b> ve rahat yürüyebildiğinden emin ol.</li>
<li><b>Havayı hesaba kat</b> Nötr bir kaban ve şemsiye, vardığında derli toplu görünmeni sağlar.</li>
</ol>
<h2>Rahatlık önemlidir</h2>
<p>İçinde hareket edip rahat nefes alabildiğin bir kombin odaklanmana yardım eder. Yeni bir takım sert geliyorsa önce bir akşam evde giy. Özgüven, herhangi bir marka ya da renkten daha çok yansır.</p>
<h3>Emin değilsen biraz daha resmi giyin</h3>
<p>Biraz fazla şık giyinmek nadiren kimsenin aleyhine olur; fazla rahat giyinmek ise dikkat dağıtabilir. Çıkarabileceğin bir blazer iyi bir orta yoldur.</p>""",
     faq=[("İş görüşmesine ne giymeliyim?", "Şirketin gündelik kıyafet kuralından bir adım daha resmi giyin. Kurumsal pozisyonlar için takım; çoğu ofis için kumaş pantolon ya da etekle blazer; girişimler için smart casual."),
          ("İş görüşmesinde business casual uygun mu?", "Evet, business casual ya da rahat bir kültüre sahip şirketler için. Chino ya da kumaş pantolonla blazer ve yakalı bir gömlek veya bluz güvenli bir seçimdir."),
          ("İş görüşmesi için en iyi renkler hangileri?", "En güvenli renkler beyaz ya da açık mavi bir gömlekle lacivert, antrasit, gri ve siyahtır. Biraz kişilik katmak istersen tek bir vurgu rengi ekle."),
          ("Online iş görüşmesine ne giymeliyim?", "Arka planınla kontrast oluşturan, düzgün yakalı düz renkli bir üst. İnce çizgilerden ve kalabalık desenlerden kaçın; ayağa kalkman gerekebilir diye tamamen giyinik ol.")],
     related=["business-casual", "suits-blazers", "shirts-blouses"]),

dict(key="date-night", kind="k2", lang="tr", path="/tr/kombinler/randevu/",
     title="Randevu Kombin Önerileri: İlk Buluşma, Akşam Yemeği, İçki",
     desc="İlk buluşma, akşam yemeği, içki, sinema ve açık hava randevuları için kadın ve erkek kombin önerileri; sana benzeyen bir görünüm seçmek için ipuçlarıyla.",
     h1="Randevu kombin önerileri",
     intro="En iyi randevu kombini plana uyar ve yine de iyi bir gününde senin gibi hissettirir. Randevu türüne göre bu fikirleri kullan, sonra düşündüğün parçaları kendi fotoğrafında önizle.",
     img="ex3-result",
     body="""<h2>Kombini plana göre seç</h2>
<div class="table-scroll"><table>
<tr><th>Randevu</th><th>Kombin fikirleri</th></tr>
<tr><td>İlk buluşma, kahve ya da içki</td><td>İyi bir kot, güzel bir üst ya da gömlek, sevdiğin bir ceket. Rahat ama özenle seçilmiş.</td></tr>
<tr><td>Şık bir restoranda akşam yemeği</td><td>Saten ya da kruvaze elbise, kumaş pantolonla saten üst; erkekler için blazerla gömlek ya da ince triko</td></tr>
<tr><td>Kokteyl bar</td><td>Daha koyu bir renk, saten gömlek ya da iddialı küpeler gibi tek bir dikkat çekici parça</td></tr>
<tr><td>Sinema ya da rahat bir akşam</td><td>Yumuşak triko, düz paça kot, temiz spor ayakkabı ya da bot</td></tr>
<tr><td>Açık hava, piknik ya da yürüyüş</td><td>Yazlık elbise ya da keten gömlek, rahat düz ayakkabı, hafif bir katman</td></tr>
<tr><td>Aktivite (bowling, mini golf)</td><td>Kot ya da chino, içinde rahat hareket edebileceğin dar bir tişört ya da üst</td></tr>
</table></div>
<h2>Kadınlar için fikirler</h2>
<ul>
<li><b>Saten etek ve vücudu saran triko,</b> sonbahar ve kış akşamları için bilek botlarıyla.</li>
<li><b>Balon kollu ya da çiçekli bluz,</b> gündüz ya da rahat bir randevu için düz paça kotla.</li>
<li><b>Kruvaze elbise,</b> düz renkte ya da küçük desenli; kolayca şıklaştırılır ya da sadeleştirilir.</li>
<li><b>Saten bluz ve bol paça pantolon,</b> hem rahat hem şık olmak istediğin bir akşam yemeği için.</li>
</ul>
<h2>Erkekler için fikirler</h2>
<ul>
<li><b>Koyu kot, oxford gömlek ve rahat bir ceket</b> neredeyse her ilk buluşmada işe yarar.</li>
<li><b>Tişörtün üstüne ince merinos triko,</b> rahat bir akşam yemeği için chino ile.</li>
<li><b>Sade bir tişörtün üstüne astarsız blazer,</b> daha şık bir yerde içki için.</li>
<li>Temiz ayakkabılar önemlidir: iyi durumda deri spor ayakkabılar, loafer'lar ya da botlar.</li>
</ul>
<h2>Bir randevu kombinini işe yarar kılan ne?</h2>
<ol class="checks">
<li><b>Rahatlık</b> Oturacak, yürüyecek, belki dağınık bir yemek yiyeceksin. Düzeltmek zorunda kalmayacağın parçalar seç.</li>
<li><b>Tek odak noktası</b> Bir renk, bir yaka ya da bir aksesuar. Hepsi birden değil.</li>
<li><b>Hava ve mekân</b> Hava durumuna ve dışarıda olup olmayacağına bak.</li>
<li><b>Kalıp ve durum</b> İyi oturan basic parçalar, çeken ya da kırışan trend bir parçadan iyidir.</li>
<li><b>Sana benziyor</b> Normal bir günde asla giymeyeceğin bir şeyse kostüm gibi hissettirebilir.</li>
</ol>
<h2>Randevudan önce yeni parçayı dene</h2>
<p>Akşam için yeni bir şey istiyorsan önce önizle. Fashion Try On'a tam boy fotoğrafını ve üstün ya da elbisenin ürün görselini yükle, rengin ve modelin sende nasıl durduğunu gör. Bu sayfadaki sarı çiçekli balon kollu bluz, sade bir askılı bluz fotoğrafından oluşturulmuş gerçek bir sonuç. Bir iki gün erken sipariş vermek, onu bizzat deneyip bedenini kontrol etmeye de zaman bırakır.</p>
<h2>Bakım ve küçük ayrıntılar</h2>
<p>Küçük ayrıntılar kombini tamamlanmış gösterir: ütülü kıyafetler, temiz ayakkabılar, sade bir saat ya da küpe ve mekâna uygun bir çanta. Sevdiğin bir koku seç, hafif tut ve acele etmeden hazırlanmak için kendine yeterince zaman tanı.</p>
<p>Her şeyden önce, zaten içinde kendini iyi hissettiğin bir şey seç. Tek bir yeni ayrıntıyla tanıdık bir favori, çoğu zaman tamamen yeni bir kombinden daha iyi sonuç verir.</p>""",
     faq=[("İlk buluşmada ne giymeliyim?", "Mekâna uyan ve gündelik kombininden bir adım daha şık bir şey: kahve, içki ya da rahat bir akşam yemeği için güzel bir üst ya da gömlek ve ceketle iyi bir kot işe yarar."),
          ("Akşam yemeği randevusuna ne giyilir?", "Kruvaze ya da saten bir elbise veya kumaş pantolonla saten bir üst; erkekler için koyu pantolon ya da chino ile gömlek veya ince triko ve isteğe bağlı bir blazer."),
          ("Randevu için hangi renkler iyi?", "Kendini özgüvenli hissettiren ve ten rengine uyan renkler giy. Lacivert, bordo ve siyah gibi koyu tonlar akşamlar için kolaydır; daha canlı tonlar gün ışığında iyi görünür.")],
     related=["party", "dresses", "tops-tshirts"]),

dict(key="city-vacation", kind="k2", lang="tr", path="/tr/kombinler/sehir-tatili/",
     title="Şehir Tatili Kombinleri: Şehir Gezisi İçin Ne Götürülür?",
     desc="Şehir tatili kombin önerileri ve kapsül bavul listesi: rahat yürüyüş kombinleri, şık akşam yemeği görünümleri, hava için katmanlar ve az parçayı eşleştirme.",
     h1="Şehir tatili kombin önerileri",
     intro="Şehir gezisi uzun yürüyüş günleri, müzeler, kafeler ve belki güzel bir akşam yemeği demektir; çoğu zaman da yalnızca bir kabin bavuluyla. Kolayca eşleşen küçük bir kapsül gardırop hepsini karşılar.",
     img="ex2-result",
     body="""<h2>Şehir tatili için bir kapsül oluştur</h2>
<p>Lacivert, beyaz ve deve tüyü ya da siyah, gri ve denim gibi iki üç temel renk ve bir vurgu rengi seç. Her üst her altla uyumlu olmalı. Böylece bir hafta şaşırtıcı derecede az parçayla geçer.</p>
<h3>4-5 gün için bavul listesi</h3>
<ul>
<li>2 alt: düz ya da bol paça kot ve bir kumaş pantolon veya midi etek</li>
<li>4 üst: iki tişört, bir bluz ya da gömlek, bir ince triko</li>
<li>Gündüzden akşama giyilebilecek 1 elbise</li>
<li>Mevsime uygun 1 ceket: kot ceket, trençkot ya da hafif yün kaban</li>
<li>2 çift ayakkabı: daha önce içinde yürüdüğün yumuşak tabanlı spor ayakkabılar, artı loafer, babet ya da bilek botu</li>
<li>Bir şal, bir çapraz çanta ve güneş gözlüğü</li>
</ul>
<h2>Aktiviteye göre kombin fikirleri</h2>
<div class="table-scroll"><table>
<tr><th>Plan</th><th>Kombin</th></tr>
<tr><td>Yürüyüş turu ve gezi</td><td>Kot, tişört, hafif ceket, spor ayakkabı, çapraz çanta</td></tr>
<tr><td>Müze ve galeriler</td><td>Triko, pantolon ya da midi etek, rahat babet; klima için katmanlar</td></tr>
<tr><td>Kafe gezmek ve alışveriş</td><td>Kotla gömlek ya da bluz, loafer</td></tr>
<tr><td>Güzel bir akşam yemeği</td><td>Elbise ya da bluzla pantolon, spor ayakkabı yerine daha şık ayakkabı, takı ekle</td></tr>
<tr><td>Yağmurlu gün</td><td>Trençkot ya da su geçirmez ceket, koyu pantolon, bot</td></tr>
<tr><td>Dini mekânlar</td><td>Kapalı omuzlar ve dizler; yanında bir şal taşı</td></tr>
</table></div>
<h2>Hava durumu ipuçları</h2>
<h3>Yazın şehirler</h3>
<p>Keten, pamuk ve bol kesimler. Midi bir elbise ya da keten pantolon seni serin tutar ve neredeyse her yerde kabul görür. Akşamlar ve kapalı mekânlar için hafif bir katman al.</p>
<h3>Kışın şehirler</h3>
<p>Nötr renkte sıcak bir kaban işin çoğunu yapar. Trikoların altına ince merinos ya da termal parçalar giy ve ıslak kaldırımlar için kaymaz tabanlı botlar seç.</p>
<h2>Yeni seyahat parçalarını bavula koymadan önce dene</h2>
<p>Gezi için birkaç yeni parça mı alıyorsun? Gitmeden önce birbirleriyle uyumlu olduklarından emin ol. Ürün fotoğraflarını aynı tam boy fotoğrafla Fashion Try On'a tek tek yükle ve renklerin ve modellerin kapsülüne uyup uymadığına bak; bu sayfadaki çiçek desenli bluz, bütün bir şehir gardırobunun merkezi olabilecek gerçek bir deneme. Ayakkabıları giyip bedenini bizzat kontrol edebilmek için erken sipariş ver.</p>
<h2>Yola çıkmadan önce kontrol listesi</h2>
<ol class="checks">
<li><b>Her üst her altla uyuyor</b> Her şeyi yan yana koy ve kombinleri dene.</li>
<li><b>Ayakkabılar alışılmış</b> 20.000 adımlık bir günde yeni ayakkabı giymek hatadır.</li>
<li><b>Bir şık kombin</b> Akşam yemeği ya da bir gösteri için.</li>
<li><b>Katmanlar</b> Şehirler sabah soğuk, öğlen sıcak olabilir.</li>
<li><b>Kırışıklık kontrolü</b> Triko ve penye, kolalı ketenden daha iyi seyahat eder.</li>
</ol>
<h2>Çift görev yapan aksesuarlar</h2>
<p>Büyük bir şal soğuk akşamlarda omuz örtüsü, dini mekânlarda örtü ve trende yastık olur. Güvenli kapanan bir çapraz çanta, kalabalık yerlerde bez çantadan daha güvenlidir. Güneş gözlüğü ve katlanır bir şemsiye neredeyse hiç yer kaplamaz ve birçok günü kurtarır.</p>""",
     faq=[("Şehir tatilinde ne giymeliyim?", "Rahat yürüyüş ayakkabıları, kot ya da pantolon, birbiriyle eşleşen renklerde sade üstler ve havaya uygun bir ceket; artı akşam yemeği için bir şık kombin."),
          ("5 günlük şehir gezisi için kaç kombin götürmeliyim?", "Yaklaşık iki alt, dört üst, bir elbise ve bir ceketten oluşan bir kapsülle beş gün için fazlasıyla kombin oluşturabilirsin."),
          ("Şehir tatili için en iyi ayakkabılar hangileri?", "Yürüyüş günleri için önceden alıştığın yumuşak tabanlı spor ayakkabılar, akşamlar için de bir çift babet, loafer ya da bilek botu.")],
     related=["weekend-casual", "jackets-coats", "shop-online-smarter"]),

dict(key="business-casual", kind="k2", lang="tr", path="/tr/kombinler/business-casual/",
     title="Business Casual Kombinler: Kadın ve Erkek İçin Ofis Şıklığı",
     desc="Business casual bugün ne anlama geliyor? Kadın ve erkek için kombin fikirleri, kaçınılacaklar, ofis için kapsül gardırop ve iş için mevsimlik ipuçları.",
     h1="Business casual kombin önerileri",
     intro="Business casual, takım elbise ile hafta sonu kıyafetleri arasında durur; bu yüzden pek çok kişinin kafasını karıştırır. İşte genellikle ne anlama geldiği, işe yarayan kombin formülleri ve küçük bir ofis gardırobunun nasıl kurulacağı.",
     img="ex2-result",
     body="""<h2>Business casual ne demek?</h2>
<p>Çoğu ofiste business casual, şık ama resmi olmayan demektir: takım elbise şart değil, ama spor kıyafetler ya da plaj kıyafetleri de yok. Yakalı gömlekler, bluzlar, trikolar, chino'lar, kumaş pantolonlar, diz boyu ya da daha uzun etekler ve sade hatlı elbiseler işin temelidir. Her iş yeri bunu farklı yorumlar; bu yüzden ilk haftalarında iş arkadaşlarının ve yöneticilerinin ne giydiğine dikkat et.</p>
<h2>Kombin formülleri</h2>
<div class="table-scroll"><table>
<tr><th>Formül</th><th>Kadın</th><th>Erkek</th></tr>
<tr><td>Blazer + basic parçalar</td><td>Blazer, ipek ya da pamuklu bluz, düz paça pantolon, loafer</td><td>Blazer, oxford gömlek, chino, deri ayakkabı</td></tr>
<tr><td>Triko + pantolon</td><td>İnce triko, bol paça pantolon, bilek botu</td><td>Yakalı gömleğin üstüne merinos bisiklet yaka, yün pantolon</td></tr>
<tr><td>Elbise + katman</td><td>Hırka ya da blazerla kalem veya gömlek elbise</td><td>-</td></tr>
<tr><td>Etek + üst</td><td>Midi etek, içeri sokulmuş bluz ya da triko, kalın topuk</td><td>-</td></tr>
<tr><td>Smart casual cuma</td><td>Koyu kot, bluz, blazer</td><td>Koyu kot, düğmeli gömlek, temiz deri spor ayakkabı</td></tr>
</table></div>
<h2>Kaçınılacaklar</h2>
<ul>
<li>Ofisin gerçekten rahat değilse yırtık ya da çok soluk kotlar.</li>
<li>Baskılı tişörtler, spor kıyafetleri ve parmak arası terlikler.</li>
<li>Çok kısa etekler, derin yakalar ve altına bir şey giyilmemiş transparan üstler.</li>
<li>Kırışık gömlekler: iyi ütülenmiş sade bir kombin, buruşuk trend bir kombinden iyidir.</li>
</ul>
<h2>Ofis için bir kapsül</h2>
<ol>
<li>Lacivert, siyah ya da gri iki kumaş pantolon, artı bir chino</li>
<li>Dört beş üst: beyaz gömlek, çizgili düğmeli gömlek, desenli bir bluz, iki ince triko</li>
<li>Her şeyle uyan bir blazer</li>
<li>Bir kalem ya da gömlek elbise; erkekler için ikinci bir blazer</li>
<li>Loafer ve bir çift daha şık ayakkabı</li>
</ol>
<p>Bu parçalarla aynı kombini tekrarlamadan iki haftalık farklı kombinler oluşturabilirsin.</p>
<h2>İş kıyafetlerini almadan önce dene</h2>
<p>İş kıyafetleri, birkaç parça sipariş etmeden önce renk ve modeli test etmek için iyi bir alandır. Fashion Try On'da “Striped Button-Up”, “White Silk Blouse”, “Checkered Shirt” ve “Black Formal Shirt” gibi göz atabileceğin gömlekler var; ayrıca 2. adımda bir blazerın ya da pantolonun herhangi bir ürün fotoğrafını yükleyebilirsin. Bunları kendi fotoğrafında karşılaştır ve zaten sahip olduklarınla uyumlu olanları tut.</p>
<h2>Mevsimlik ipuçları</h2>
<h3>Yaz</h3>
<p>Keten karışımlı pantolonlar, kısa kollu bluzlar, hafif trikolar ve uygun görülen yerlerde çorapsız loafer'lar. Toplantılar ve klima için masanda hafif bir blazer bulundur.</p>
<h3>Kış</h3>
<p>Blazerların altına balıkçı yakalar, yün pantolonlar, külotlu çorapla triko elbiseler ve ceketin üstüne olan şık bir kaban.</p>
<h2>Kontrol listesi</h2>
<ol class="checks">
<li><b>Temiz ve ütülü</b> Gömlekleri ve pantolonları buharla.</li>
<li><b>Düzgün kalıp</b> Yerde sürünmeyen paçalar, bilekte biten kollar.</li>
<li><b>Nötr temel</b> Çoğunlukla nötr renkler, bir renk ya da desenle.</li>
<li><b>Toplantıya hazır</b> Yakında duran bir blazer her kombini daha resmi yapar.</li>
</ol>
<h3>Emin değilsen</h3>
<p>İlk haftalarında biraz daha şık giyin, sonra ekibin normal günlerde ve müşteri günlerinde ne giydiğini görünce ayarla.</p>
<p>Ofiste nötr bir blazer ve bir çift şık ayakkabı bulundurmak, takvimine bir toplantı düştüğünde rahat bir kombini şıklaştırmanın kolay yoludur.</p>""",
     faq=[("Kadınlar için business casual nedir?", "Kumaş pantolon ya da diz boyu etek, bluz ya da ince triko, isteğe bağlı bir blazer ve loafer ya da kalın topuk gibi kapalı ayakkabılar. Sade hatlı elbiseler de uygundur."),
          ("Erkekler için business casual nedir?", "Chino ya da yün pantolon, yakalı gömlek ya da ince triko, isteğe bağlı bir blazer ve deri ayakkabı ya da temiz deri spor ayakkabı. Kravat genellikle gerekmez."),
          ("Kot business casual sayılır mı?", "Pek çok ofiste, özellikle cuma günleri, blazer ya da şık bir gömlekle giyilen koyu ve yırtıksız kot uygundur. Önce iş yerinin alışkanlıklarına bak.")],
     related=["job-interview", "shirts-blouses", "suits-blazers"]),

dict(key="party", kind="k2", lang="tr", path="/tr/kombinler/parti/",
     title="Parti Kombin Önerileri: Doğum Günü, Yılbaşı ve Kokteyl",
     desc="Doğum günü, yılbaşı ve ofis partileri, kokteyl ve ev partileri için kadın ve erkek kombin önerileri; bir parti görünümünü önce fotoğrafında denemenin yolu.",
     h1="Parti kombin önerileri",
     intro="Parti kombinleri, davetiyeye uyarken renk, doku ya da parıltıyla biraz eğlenmekle ilgilidir. Parti türüne göre bu fikirleri kullan, sonra göz koyduğun parçayı sipariş vermeden önce önizle.",
     img="ex1-result",
     body="""<h2>Etkinliğe göre parti kombinleri</h2>
<div class="table-scroll"><table>
<tr><th>Parti</th><th>Kadın</th><th>Erkek</th></tr>
<tr><td>Kokteyl partisi</td><td>Diz boyu ya da midi elbise, saten etek ve ince triko</td><td>Koyu renk takım ya da blazer ve pantolon, kravat isteğe bağlı</td></tr>
<tr><td>Yılbaşı partisi</td><td>Kadife, payet ya da metalik detaylar, mücevher tonları</td><td>Kadife ya da koyu blazer, balıkçı yaka ya da kolalı gömlek</td></tr>
<tr><td>Ofis partisi</td><td>Neşeli ama işe uygun: saten bluz, midi elbise</td><td>Blazer ve şık gömlek, belki eğlenceli bir triko</td></tr>
<tr><td>Doğum günü yemeği ya da kulüp</td><td>Mini ya da saten elbise, kotla iddialı bir üst</td><td>Koyu kot, vücudu saran gömlek, deri ceket</td></tr>
<tr><td>Ev partisi</td><td>Güzel bir üst ve kot, spor ayakkabıyla sade bir elbise</td><td>Triko ya da rahat gömlek, chino ya da kot</td></tr>
<tr><td>Bahçe ya da yaz partisi</td><td>Canlı renkli yazlık elbise, katlı ya da çiçekli elbise</td><td>Keten gömlek, açık renk chino</td></tr>
</table></div>
<h2>Bir kombini daha eğlenceli hissettirmenin yolları</h2>
<ul>
<li><b>Doku:</b> kadife, saten, payet, dantel ya da metalik triko.</li>
<li><b>Renk:</b> özellikle kışın kırmızı, zümrüt yeşili, kobalt mavisi ya da cesur bir desen.</li>
<li><b>Tek bir iddialı parça:</b> dikkat çekici bir kol, parıltılı bir üst ya da öne çıkan ayakkabılar; gerisi sade.</li>
<li><b>Aksesuarlar:</b> küpeler, küçük bir gece çantası, bir cep mendili.</li>
</ul>
<h2>Denenecek parti görünümleri</h2>
<h3>Kırmızı katlı elbise</h3>
<p>Bu sayfada görünen kırmızı elbise, pembe kısa ceket ve etek giymiş bir kadının gündelik fotoğrafından yapılmış gerçek bir deneme sonucu. Bunun gibi güçlü bir renk hem yaz partilerinde hem de neşeli akşamlarda işe yarar; yazın sandalet, kışın külotlu çorap ve botla tamamla.</p>
<h3>Saten gömlek ve kumaş pantolon</h3>
<p>Düz paça bir pantolonun üstüne pembe, şampanya ya da siyah saten veya ipeksi bir gömlek, resmi olmadan şıktır. Uygulamanın “Shirts” koleksiyonunda kendi fotoğrafında önizleyebileceğin bir “Pink Satin Shirt” var.</p>
<h3>Payetli üst ve kot</h3>
<p>Parıltı giymenin en kolay yolu: koyu bir kotla payetli ya da metalik bir üst, sade topuklular ya da botlar.</p>
<h2>Sipariş vermeden önce önizle</h2>
<p>Parti parçaları genellikle cesurdur; bu da onları kendi üstünde hayal etmeyi zorlaştırır. Ürün fotoğrafını kaydet ve tam boy bir fotoğrafla Fashion Try On'un 2. adımında yükle; rengi ve modeli üstünde gör, sonra karar vermeden önce sonucu kaydet ya da bir arkadaşınla paylaş.</p>
<h2>Kontrol listesi</h2>
<ol class="checks">
<li><b>Kıyafet kuralı</b> Davetiyeye bak ya da ev sahibine sor.</li>
<li><b>Dans testi</b> Rahatça hareket edebiliyor, oturabiliyor ve kollarını kaldırabiliyor musun?</li>
<li><b>Ayakkabılar</b> Saatlerce ayakta durabileceğin ayakkabılar giy.</li>
<li><b>Hava</b> Kombinle uyumlu bir kaban planla.</li>
</ol>
<h2>Mevsime göre parti fikirleri</h2>
<p>Yazın hafif kumaşlar, canlı renkler ve sandalet ya da espadril seç; kışın kadife, saten, yün, külotlu çorap ve bilek botlarına, kombinine uyan bir kabana yönel. Yılbaşı gecesi için metalikler ve payetler tam yerinde olur; bir doğum günü yemeği için ise güçlü bir renk ya da iddialı bir üst genellikle yeterlidir.</p>
<p>Ne kadar şık giyinmen gerektiğinden emin değilsen ev sahibine ya da partiye gelecek bir arkadaşına sor. Bir blazerı çıkarmak ya da ayakkabı değiştirmek, bütün akşam fazla sade giyindiğini hissetmekten daha kolaydır.</p>""",
     faq=[("Partiye ne giymeliyim?", "Parti türüne uy: kokteyl etkinlikleri için kokteyl elbisesi ya da blazer, yılbaşı partileri için eğlenceli dokular, ev partileri için kotla güzel bir üst."),
          ("Ofisin yılbaşı partisine ne giymeliyim?", "Neşeli ama hâlâ işe uygun bir şey: pantolonla saten bluz, kadife blazer ya da midi elbise gibi; çok kısa ya da açık parçalardan kaçın."),
          ("Kotu parti için nasıl şıklaştırırım?", "Koyu ve temiz bir kot seç; saten, payetli ya da ipeksi bir üst, yapılı bir ceket ve topuklu ya da parlak botlarla kombinle.")],
     related=["date-night", "dresses", "wedding-guest"]),

dict(key="weekend-casual", kind="k2", lang="tr", path="/tr/kombinler/hafta-sonu/",
     title="Hafta Sonu Günlük Kombinler: Rahat ama Derli Toplu",
     desc="Ayak işleri, brunch, park ve seyahat için hafta sonu günlük kombin önerileri. Kot, tişört, triko ve spor ayakkabıyla derli toplu görünen kolay formüller.",
     h1="Hafta sonu günlük kombin önerileri",
     intro="Hafta sonu kombinleri kolay ve rahat olmalı, ama yine de bir seçim yaptığın belli olmalı. İyi oturan parçalardan oluşan birkaç basit formül tüm ihtiyacın olan şey.",
     img="ex3-result",
     body="""<h2>Rahat ile dağınık arasındaki fark</h2>
<p>Günlük kombinler, parçalar iyi oturduğunda, renkler birbiriyle uyumlu olduğunda ve en az bir parçanın biraz yapısı olduğunda güzel görünür. Düz paça bir kot ve ütülü bir tişört bilinçli görünür; bol ve soluk bir kot ile esnemiş bir tişört ise hiç giyinmemişsin gibi görünür. Temiz spor ayakkabılar ya da iyi kesimli bir ceket gibi küçük iyileştirmeler farkı yaratır.</p>
<h2>Kolay kombin formülleri</h2>
<div class="table-scroll"><table>
<tr><th>Formül</th><th>Ne için iyi?</th></tr>
<tr><td>Düz paça kot + beyaz tişört + kot ya da utility ceket + spor ayakkabı</td><td>Ayak işleri, kahve, şehirde dolaşmak</td></tr>
<tr><td>Midi etek + vücudu saran tişört ya da triko + spor ayakkabı</td><td>Brunch, pazar yerleri, şehirde bir gün</td></tr>
<tr><td>Bol paça pantolon + askılı bluz ya da atlet + hırka</td><td>Akşamları serinleyen sıcak günler</td></tr>
<tr><td>Chino + oxford gömlek ya da polo + loafer</td><td>Aileyle öğle yemeği, rahat buluşmalar</td></tr>
<tr><td>Yazlık elbise ya da balon kollu bluz + sandalet</td><td>Park günleri, piknikler, yaz hafta sonları</td></tr>
<tr><td>Triko kazak + kot + bot + kaban</td><td>Sonbahar ve kış hafta sonları</td></tr>
</table></div>
<h2>Sahip olmaya değer parçalar</h2>
<ul>
<li>Sana gerçekten iyi oturan bir kot</li>
<li>Beyaz, siyah ve sevdiğin bir renkte kaliteli tişörtler</li>
<li>Bir hırka ya da bisiklet yaka triko</li>
<li>Bir kot, utility ya da hafif kapitone ceket</li>
<li>Temiz, rahat spor ayakkabılar ve bir çift sandalet ya da bot</li>
<li>Basic parçalardan fazlasını istediğin günler için desenli ya da renkli bir üst</li>
</ul>
<h2>Kişilik katmak</h2>
<p>Hafta sonları, işe giymeyeceğin bir deseni ya da rengi denemek için iyi bir zamandır. Bu sayfadaki deneme örneğinde görünen sarı bluz gibi çiçekli balon kollu bir üst, sade bir kotu bir kombine dönüştürür. Çizgili gömlekler, kareli gömlekler ve canlı bir triko hem kadınlar hem erkekler için aynı işi görür.</p>
<h2>Günlük parçaları sepete eklemeden önce dene</h2>
<p>Günlük basic parçalar kolay görünür, ama renk ve modellerin yine de sana uyması gerekir. Fashion Try On ile 2. adımda bir tişörtün, gömleğin ya da ceketin ürün fotoğrafını yükleyip kendi tam boy fotoğrafında görebilir ya da uygulamanın “Shirts” ve “Pants” kategorilerine göz atabilirsin. Birkaç seçeneği karşılaştırmak için “Try Another Outfit”i kullan, sonra beğendiğini Fotoğraflar'a kaydet.</p>
<h2>Kontrol listesi</h2>
<ol class="checks">
<li><b>Önce kalıp</b> İyi oturan günlük parçalar, oturmayan pahalı parçalardan daha iyi görünür.</li>
<li><b>Bir yapılı parça</b> Bir ceket, bir yaka ya da kumaş pantolon.</li>
<li><b>Temiz ayakkabılar</b> Tüm kombini toparlarlar.</li>
<li><b>Gün için katman</b> Değişen hava için bir triko ya da ceket.</li>
</ol>
<h2>Havaya göre hafta sonu kombinleri</h2>
<p>Sıcak günlerde keten gömlekler, pamuklu elbiseler ve sandaletler seni rahat tutar. Hava serinken tişörtün üstüne bir triko giy ve hafif bir ceket ekle. Kışın spor ayakkabıları botlarla değiştir ve kapitone bir ceket ya da yün gömlek ceket gibi günlük giymekten mutlu olacağın sıcak bir dış giyim al.</p>
<p>Aklında birkaç hazır kombin tut; böylece ağır geçen bir sabah giyinmek yirmi dakika değil bir dakika sürer.</p>""",
     faq=[("İyi bir hafta sonu günlük kombini nedir?", "Düz paça kot, iyi oturan bir tişört, hafif bir ceket ve temiz spor ayakkabılar güvenilir bir formüldür. Görünümü değiştirmek için tişörtü desenli bir üst ya da trikoyla değiştir."),
          ("Günlük kıyafetlerle nasıl derli toplu görünürüm?", "İyi oturan parçalar seç, birbiriyle uyumlu renklere bağlı kal, ceket ya da yakalı gömlek gibi yapılı bir parça ekle ve ayakkabılarını temiz tut."),
          ("Erkekler hafta sonu ne giymeli?", "Tişört, polo, oxford ya da kareli gömlekle kot ya da chino, rahat bir ceket ve spor ayakkabı ya da loafer.")],
     related=["tops-tshirts", "pants-jeans", "city-vacation"]),

dict(key="how-virtual-try-on-works", kind="k3", lang="tr", path="/tr/rehberler/sanal-kabin-nasil-calisir/",
     title="Sanal Kabin Nasıl Çalışır? Yapay Zeka ile Kıyafet Deneme",
     desc="Yapay zeka destekli sanal kabin nasıl çalışır: fotoğrafına ve kıyafet görseline ne olur, sonuç neyi gösterir, neyi göstermez ve gerçekçi sonuç nasıl alınır.",
     h1="Sanal kabin nasıl çalışır?",
     intro="Sanal kabin, hiç üstüne giymediğin bir kıyafeti giymiş halini gösteren bir görsel oluşturmak için yapay zeka kullanır. Neyi yapıp neyi yapmadığını bilmek, gerçekçi sonuçlar almana ve alışverişte bunları iyi kullanmana yardım eder.",
     img="screen-3",
     body="""<h2>Temel fikir</h2>
<p>Bir kıyafet deneme uygulaması iki görsel alır: senin bir fotoğrafın ve bir kıyafetin fotoğrafı. Ardından bir görsel üretim modeli, yüzünü, vücudunu, duruşunu ve arka planı korurken giydiğin şeyi yeni parçayla değiştiren yeni bir görsel oluşturur. Bunun için omuzlarının, belinin ve bacaklarının nerede olduğunu ve kumaşın onların üzerinde nasıl düşeceğini anlaması gerekir.</p>
<h2>Adım adım ne olur?</h2>
<ol>
<li><b>Fotoğrafını okumak.</b> Model vücut hatlarını, duruşunu ve şu anda giydiğin kıyafetleri tanımlar.</li>
<li><b>Kıyafeti okumak.</b> Parçanın türünü (elbise, gömlek, ceket, pantolon), rengini, desenini, yakasını, kollarını ve boyunu çıkarır.</li>
<li><b>Sonucu oluşturmak.</b> Kıyafeti vücuduna çizer, duruşuna ve oranlarına göre ayarlar ve fotoğrafındaki ışıkla harmanlar.</li>
</ol>
<h2>Fashion Try On'da nasıl görünür?</h2>
<p>Fashion Try On'da süreç üç adımdır: “Upload Your Photo”, “Choose Clothing” (kendi kıyafet fotoğrafını yüklemek için “Upload” ya da hazır gömlek, elbise, ceket ve pantolon koleksiyonu için “Browse”) ve “Select Gender” (“None”, “Female” ya da “Male”). “Try On Outfit”e dokunduğunda “Your Virtual Try-On Result” ekranı gelir; sonucu Fotoğraflar'a kaydedebilir, paylaşabilir ya da “Try Another Outfit” ile değiştirebilirsin. Önceki görünümler “View History”de kalır.</p>
<h2>Sanal deneme neyi gösterir, neyi göstermez?</h2>
<div class="table-scroll"><table>
<tr><th>İyi gösterir</th><th>Göstermez</th></tr>
<tr><td>Cildinin ve saçının yanında renk</td><td>Belirli bir bedenin olup olmayacağı</td></tr>
<tr><td>Model, yaka ve kol şekli</td><td>Kumaşın tam dokusu, ağırlığı ya da esnekliği</td></tr>
<tr><td>Genel boy ve oranlar</td><td>Kıyafetin kesin ölçüleri</td></tr>
<tr><td>Bir desenin sende nasıl durduğu</td><td>Kalite, dikiş ya da yıkamada nasıl davrandığı</td></tr>
</table></div>
<p>Sonucu görünümün gerçekçi bir önizlemesi olarak düşün. Hangi modeli ve rengi istediğine karar vermek için kullan, beden için ise ölçülerini ve satıcının beden tablosunu kullan.</p>
<h2>Gerçekçi sonuçlar nasıl alınır?</h2>
<ol class="checks">
<li><b>Tam boy fotoğraf</b> Baştan ayağa, ayakta, kameraya dönük.</li>
<li><b>Eşit ışık</b> Güçlü arka ışık ya da sert gölgeler yok.</li>
<li><b>Vücudu saran kıyafetler</b> Kalın montlar ve katmanlar yeni kıyafeti yerleştirmeyi zorlaştırır.</li>
<li><b>Fotoğrafta yalnızca sen</b> Başka kimsenin olmadığı düzenli bir arka plan.</li>
<li><b>Temiz bir kıyafet görseli</b> Ana ürün fotoğrafı, önden görünüm, parçanın tamamı görünür, kolaj ya da yazı yok.</li>
<li><b>Doğru cinsiyet seçeneği</b> Uygunsa “Female” ya da “Male”, değilse “None” seç.</li>
</ol>
<h2>Gizlilik ve onay</h2>
<p>Yalnızca kendi fotoğraflarını ya da buna onay vermiş yetişkinlerin fotoğraflarını yükle. Deneme görsellerine diğer kişisel fotoğrafların gibi davran ve yalnızca seçtiğin kişilerle paylaş.</p>
<h2>Alışverişte neden kullanmalı?</h2>
<p>Asıl fayda, hataları erkenden elemektir. Bir renk seni yorgun gösteriyorsa ya da bir kesim oranlarına uymuyorsa bunu kargo geldikten sonra değil, ödeme yapmadan önce görürsün.</p>
<p>Sonuçlar iki görselin kalitesine göre değişir; bir deneme tuhaf görünüyorsa fotoğrafını yeniden çek ya da daha net bir ürün görseli seçip tekrar dene.</p>""",
     faq=[("Yapay zeka destekli sanal kabin nasıl çalışır?", "Senin bir fotoğrafını ve bir kıyafetin fotoğrafını alır, ardından yüzünü, vücudunu ve duruşunu koruyarak seni yeni parçayla giydiren yeni bir görsel oluşturur."),
          ("Sanal kabin doğru sonuç verir mi?", "Model, renk ve oranların gerçekçi bir önizlemesidir, bir ölçüm aracı değildir. Belirli bir bedenin olup olmayacağını söyleyemez."),
          ("Sanal deneme için nasıl bir fotoğraf gerekir?", "Eşit ışıkta, kameraya dönük ayakta durduğun, vücudunu saran kıyafetler giydiğin ve kadrajda yalnızca senin olduğun net, tam boy bir fotoğraf."),
          ("Herhangi bir siteden kıyafet deneyebilir miyim?", "Yükleme kabul eden uygulamalarda evet. Ürün fotoğrafını mağazadan kaydet ve kıyafet görseli olarak yükle.")],
     related=["shop-online-smarter", "mens-virtual-try-on", "dresses"]),

dict(key="shop-online-smarter", kind="k3", lang="tr", path="/tr/rehberler/online-kiyafet-alisverisi-daha-az-iade/",
     title="Online Kıyafet Alırken İadeden Kaçınmak: 12 Pratik İpucu",
     desc="Online kıyafet alışverişinde daha az iade için pratik ipuçları: ölçü almak, beden tablosu ve kumaş okumak, yorumlara bakmak, modeli önizlemek ve iade kuralları.",
     h1="Online kıyafet alışverişini daha akıllı yap",
     intro="Online kıyafet iadelerinin çoğu aynı birkaç sorundan kaynaklanır: yanlış beden, sende farklı duran bir model ya da beklenenden farklı hissettiren bir kumaş. Bu alışkanlıklar, her birini sepeti onaylamadan önce yakalamana yardım eder.",
     img="ex2-result",
     body="""<h2>Gezinmeye başlamadan önce</h2>
<ol class="checks">
<li><b>Ölçülerini bil</b> Göğüs, bel, kalça ve iç bacak boyunu mezurayla ölç. Birkaç ayda bir güncelle.</li>
<li><b>Sevdiğin kıyafetleri ölç</b> Sevdiğin bir gömleği ya da kotu düz serip göğüs genişliğini, boyunu ve iç bacak boyunu not al. Bu sayılar çoğu zaman etiketlerden daha işe yarar.</li>
<li><b>Neye ihtiyacın olduğunu bil</b> Kısa bir liste, sonunda iade edilen anlık alımları önler.</li>
</ol>
<h2>Ürün sayfasında</h2>
<ol class="checks">
<li><b>Markanın kendi beden tablosunu kullan</b> Bedenler markalar ve ülkeler arasında farklıdır. Beden dönüştürme aracımız ABD, UK ve AB etiketlerinde yardımcı olur, ama son sözü markanın tablosu söyler.</li>
<li><b>Kalıp notlarını oku</b> “Dar kalıp”, “rahat kesim”, “tam kalıp” ifadeleri ve mankenin boyu ile bedeni çok şey anlatır.</li>
<li><b>Kumaş bilgisini oku</b> Elastan esneklik katar; %100 pamuk ve keten esnemez. Polyester saten, ipekten farklı düşer ve farklı parlar.</li>
<li><b>Her fotoğrafa bak</b> Arkadan görünümler, yakın çekimler ve varsa video; boyu, transparanlığı ve kumaşın nasıl hareket ettiğini gösterir.</li>
<li><b>Yorumları yıldız için değil kalıp için oku</b> Benzer boy ya da yapıdaki kişilerin yorumlarını ve boy ile esneklik hakkındaki notları ara.</li>
</ol>
<h2>Sepeti onaylamadan önce</h2>
<ol class="checks">
<li><b>Modeli kendi üstünde önizle</b> Sanal deneme, rengin ve kesimin sana yakışıp yakışmadığını gösterir. Fashion Try On'da ürün fotoğrafını kaydet ve tam boy fotoğrafınla 2. adımda yükle.</li>
<li><b>Üç kombin hayal et</b> Sahip olduklarınla onu giymenin üç yolunu düşünemiyorsan bir kez daha düşün.</li>
<li><b>İade politikasına bak</b> Süre, kargoyu kimin ödediği ve indirimli ürünlerin iade edilip edilemediği.</li>
<li><b>Alışkanlıkla iki beden sipariş etme</b> “Ne olur ne olmaz” diye iki beden almak iade yaratır; mümkün olduğunda ölçülerinle tek bir beden seç.</li>
</ol>
<h2>Kargo geldiğinde</h2>
<ul>
<li>Parçaları aynı gün, giyeceğin ayakkabılar ve katmanlarla dene.</li>
<li>Doğal ışıkta kontrol et; renkler sarı iç mekân ampullerinde değişir.</li>
<li>Emin olana kadar etiketleri ve ambalajı sağlam tut.</li>
<li>Her iadede neyin ters gittiğini not et ki bir dahaki sefere ayarlayabilesin: beden, boy, kumaş ya da renk.</li>
</ul>
<h2>Yaygın iade nedenleri ve nasıl önlenir?</h2>
<div class="table-scroll"><table>
<tr><th>Sorun</th><th>Önlem</th></tr>
<tr><td>Çok küçük ya da çok büyük</td><td>Ölçüler, markanın tablosu ve kalıp notları</td></tr>
<tr><td>Bende farklı duruyor</td><td>Modeli ve rengi kendi fotoğrafında önizle</td></tr>
<tr><td>Kumaş beklendiği gibi değil</td><td>İçeriği oku ve yakın çekim fotoğraflara bak</td></tr>
<tr><td>Yanlış boy</td><td>İlandaki boyu ya da iç bacak boyunu sahip olduğun bir kıyafetle karşılaştır</td></tr>
<tr><td>Hiçbir şeyle uymuyor</td><td>Zaten sahip olduklarınla kombin planla</td></tr>
</table></div>
<p>Deneme görseli görünümün bir önizlemesidir, bedenin uyacağının sözü değildir; bu yüzden onu ölçülerin yerine değil, onlarla birlikte kullan.</p>
<h2>Bir beden defteri tut</h2>
<p>Sana iyi oturan parçaların markasını, ürününü ve bedenini, iade ettiğin her şeyi ve nedenini yaz. Birkaç siparişten sonra hangi markaların sana küçük ya da büyük geldiğini bilirsin; bu da zaman ve iade kazandırır.</p>""",
     faq=[("Online aldığım kıyafetleri iade etmekten nasıl kaçınırım?", "Ölçünü al, markanın beden tablosunu ve kalıp notlarını kullan, kumaş içeriğini oku, modeli kendi fotoğrafında önizle ve almadan önce iade politikasına bak."),
          ("Online alışverişte bedenimi nasıl bilirim?", "Göğüs, bel, kalça ve iç bacak boyunu ölç ve markanın tablosuyla karşılaştır. Ayrıca iyi oturan bir kıyafetinin ölçüleriyle de karşılaştır."),
          ("Sanal kabin iadeleri azaltmaya yardım eder mi?", "Yaygın bir nedende yardım eder: mankende olduğundan farklı duran bir model ya da renk. Bedenin uyup uymayacağını öngörmez; ölçülerini yine kullan.")],
     related=["how-to-measure-yourself", "how-virtual-try-on-works", "pants-jeans"]),

dict(key="how-to-measure-yourself", kind="k3", lang="tr", path="/tr/rehberler/beden-olcusu-nasil-alinir/",
     title="Beden Ölçüsü Nasıl Alınır? Göğüs, Bel, Kalça, İç Bacak Boyu",
     desc="Mezurayla kıyafet için ölçü almanın yolu: göğüs, bel, kalça, iç bacak boyu, omuz, kol ve boyun ölçüsü; ayrıca bir markanın beden tablosu nasıl okunur.",
     h1="Kıyafet için ölçü nasıl alınır?",
     intro="Etiketler markadan markaya çok değiştiği için ölçülerin, online beden seçmenin en güvenilir yoludur. Tek ihtiyacın bir mezura, bir ayna ve beş dakika.",
     img="screen-3",
     body="""<h2>Başlamadan önce</h2>
<ul>
<li><b>Yumuşak, esnek bir mezura</b> kullan. Mezura yok mu? Bir ip parçası kullan ve onu cetvelle ölç.</li>
<li><b>İnce, vücudu saran kıyafetler</b> ya da iç çamaşırı ve genelde taktığın sütyeni giy.</li>
<li>Dik ve rahat dur, ayaklar bitişik, normal nefes al.</li>
<li>Mezurayı <b>düz ve tam oturacak şekilde</b> tut, sıkma. Altına bir parmak sığabilmeli.</li>
<li>Yurt dışından alışveriş yapıyorsan ölçüleri hem inç hem santimetre olarak not al.</li>
</ul>
<h2>Temel ölçüler</h2>
<div class="table-scroll"><table>
<tr><th>Ölçü</th><th>Nasıl alınır?</th><th>Ne için kullanılır?</th></tr>
<tr><td>Göğüs (kadın)</td><td>Göğsün en dolgun yerinden, mezura sırtta düz</td><td>Elbiseler, üstler, ceketler</td></tr>
<tr><td>Göğüs (erkek)</td><td>Göğsün en geniş yerinden, kolların altından</td><td>Gömlekler, takımlar, trikolar</td></tr>
<tr><td>Doğal bel</td><td>Gövdenin en ince yerinden, genellikle göbek deliğinin üstünden</td><td>Elbiseler, etekler, yüksek bel pantolonlar</td></tr>
<tr><td>Pantolon beli</td><td>Pantolonu gerçekten giydiğin yerden</td><td>Kotlar ve pantolonlar</td></tr>
<tr><td>Kalça</td><td>Kalça ve basenin en dolgun yerinden, ayaklar bitişik</td><td>Pantolonlar, etekler, elbiseler</td></tr>
<tr><td>İç bacak boyu</td><td>Bacağın iç tarafı boyunca ağ kısmından ayak bileği kemiğine</td><td>Pantolon ve kot boyu</td></tr>
<tr><td>Omuz genişliği</td><td>Sırttan bir omuz ucundan diğerine</td><td>Blazerlar, kabanlar, gömlekler</td></tr>
<tr><td>Kol</td><td>Omuz ucundan hafif bükülmüş dirsek üzerinden bileğe</td><td>Gömlekler, ceketler</td></tr>
<tr><td>Boyun</td><td>Boynun alt kısmından, mezuranın altında bir parmak boşlukla</td><td>Erkek klasik gömlekleri</td></tr>
</table></div>
<h2>Doğru sonuç için ipuçları</h2>
<ol class="checks">
<li><b>Yardım iste</b> Omuz, sırt ve kol ölçüleri ikinci bir kişiyle daha kolaydır.</li>
<li><b>Ayna kullan</b> ve mezuranın sırtında düz durduğunu kontrol et.</li>
<li><b>İki kez ölç</b> Sayılar farklıysa ortalamasını al.</li>
<li><b>İç bacak kısayolu</b> İyi oturan bir kotun iç bacak boyunu ağ dikişinden paça ucuna kadar ölç.</li>
<li><b>Yeniden ölç</b> Birkaç ayda bir ya da kilo veya antrenmanda bir değişiklikten sonra.</li>
</ol>
<h2>Beden tablosu nasıl okunur?</h2>
<p>Ölçülerini markanın tablosunda bul. İki beden arasında kalıyorsan kıyafeti düşün: kumaş pantolon gibi vücudu saran, esnemeyen parçalarda büyük ölçüyü seç ve terziye daralttır; esnek penye ya da trikoda küçük beden çoğu zaman işe yarar. Göğsün ve kalçan farklı bedenlere düşüyorsa o kıyafet için en önemli bölgeye göre seç; örneğin etekte kalça, vücudu saran üstlerde göğüs.</p>
<p>Tablonun <b>vücut ölçülerini</b> mi yoksa <b>kıyafet ölçülerini</b> mi verdiğine bak. Kıyafet ölçüleri bolluk payı içerir; yani 40 inç göğüslü bir ceket 38 inç göğüslü bir vücuda uyabilir.</p>
<h2>Önce beden mi, önce model mi?</h2>
<p>Ölçüler “hangi beden?” sorusunu yanıtlar ama “bu bana yakışır mı?” sorusunu yanıtlamaz. İkinci soru için modeli ve rengi Fashion Try On gibi bir uygulamayla kendi fotoğrafında önizle, parçayı seçtikten sonra beden tablosuna geri dön.</p>
<h3>Kayıt tutmak</h3>
<p>Ölçülerini telefonundaki notlara kaydet; böylece alışveriş yaparken her zaman elinin altında olur.</p>""",
     faq=[("Göğüs, bel ve kalça ölçümü nasıl alırım?", "Göğüs: göğsün en dolgun yerinden. Bel: gövdenin en ince yerinden. Kalça: kalça ve basenin en dolgun yerinden. Mezurayı düz ve tam oturacak şekilde tut."),
          ("İç bacak boyumu nasıl ölçerim?", "Bacağın iç tarafı boyunca ağ kısmından ayak bileği kemiğine kadar ölç ya da iyi oturan bir kotun iç dikişini ağ dikişinden paça ucuna kadar ölç."),
          ("Mezura olmadan ölçü alabilir miyim?", "Evet. Bölgenin etrafına bir ip ya da telefon şarj kablosu sar, işaretle ve uzunluğu bir cetvel ya da metreyle ölç."),
          ("İki beden arasında kalırsam ne yapmalıyım?", "Esnemeyen, vücudu saran parçalarda büyük bedeni seç ve gerekirse terziye ver; esnek kumaşlarda küçük beden çoğu zaman olur. Kalıp notları ve yorumlar karar vermene yardım eder.")],
     related=["shop-online-smarter", "pants-jeans", "suits-blazers"]),

dict(key="dress-silhouettes", kind="k3", lang="tr", path="/tr/rehberler/elbise-modelleri/",
     title="Elbise Modelleri Rehberi: A Kesim, Kloş, Kruvaze, Kalem",
     desc="A kesim ve kloş, kruvaze, kalem, düz kesim, saten, ampir ve bodycon elbiseler açıklandı; her silüetin etkisi ve sana uygun olanı nasıl seçeceğin bu rehberde.",
     h1="Elbise silüetleri rehberi",
     intro="Silüet, bir elbisenin vücutta oluşturduğu genel şekildir ve sana neyin yakıştığını seçerken renkten ya da markadan daha önemlidir. İşte başlıca şekiller, aralarındaki farklar ve nasıl seçileceği.",
     img="ex1-result",
     body="""<h2>Başlıca elbise silüetleri</h2>
<div class="table-scroll"><table>
<tr><th>Silüet</th><th>Şekil</th><th>Ne için iyi?</th></tr>
<tr><td>A kesim</td><td>Üstte vücudu sarar, belden ya da göğüsten etek ucuna doğru A harfi gibi yavaşça genişler</td><td>Neredeyse her vücut tipi; kolay, gündelik</td></tr>
<tr><td>Kloş (fit and flare)</td><td>Üst beden ve belde vücudu sarar, sonra belden daha bol bir etekle açılır</td><td>Beli belirginleştirmek, partiler, düğünler</td></tr>
<tr><td>Kruvaze</td><td>Ön parçalar vücudun üzerinden çapraz geçer ve belde bağlanır, V yaka oluşturur</td><td>Ayarlanabilir bel, kıvrımlar, işten akşam yemeğine</td></tr>
<tr><td>Kalem</td><td>Terzi işi ve vücuda yakın, omuzdan etek ucuna düz, genellikle penslerle</td><td>İş, mülakatlar, resmi gündüz etkinlikleri</td></tr>
<tr><td>Düz kesim (shift)</td><td>Düz ve bol, belirgin bir bel olmadan omuzlardan sarkar</td><td>Rahatlık, düz vücut hatları, 60'lar tarzı</td></tr>
<tr><td>Saten (slip)</td><td>İnce askılı verev kesim, vücut üzerinde kayar</td><td>Akşam, triko ya da tişörtle katmanlama</td></tr>
<tr><td>Ampir</td><td>Göğsün hemen altında yüksek dikiş, etek oradan düşer</td><td>Bacakları uzatmak, rahatlık</td></tr>
<tr><td>Bodycon</td><td>Yukarıdan aşağıya vücudu saran esnek kumaş</td><td>Partiler, vücut hatlarını göstermek</td></tr>
<tr><td>Katlı</td><td>Aşağı indikçe hacim katan yatay katlar</td><td>Yaz, rahat ve eğlenceli görünümler</td></tr>
</table></div>
<h2>A kesim mi, kloş mu?</h2>
<p>Bu ikisi sık karıştırılır. <b>A kesim</b> elbise yavaşça ve eşit şekilde genişler; etek belde birden başlamaz, daha yumuşak ve daha az yapılıdır. <b>Kloş</b> elbise bele kadar vücuda oturur, sonra daha belirgin şekilde açılır; böylece beli daha güçlü vurgular. Belini vurgulamak istiyorsan kloşu, orta kısımda kolay ve affedici bir şey istiyorsan A kesimi seç.</p>
<h2>Kalem mi, düz kesim mi?</h2>
<p><b>Kalem</b> elbise terzilikle vücudun kıvrımlarını takip eder; <b>düz kesim</b> ise omuzlardan dümdüz sarkar ve belin yanından geçer. Kalem elbiseler derli toplu ve resmi görünür; düz kesimler rahat hissettirir ve içinde hareket etmek kolaydır.</p>
<h2>Silüet nasıl seçilir?</h2>
<ol class="checks">
<li><b>Neyi öne çıkaracağına karar ver</b> Bel, bacaklar, omuzlar ya da özellikle hiçbiri.</li>
<li><b>Etkinliği düşün</b> İş için kalem, partiler için kloş, ikisi için de kruvaze.</li>
<li><b>Kumaşı hesaba kat</b> Yapılı kumaşlar A kesim ve kloş şekilleri korur; yumuşak kumaşlar saten ve kruvazeye yakışır.</li>
<li><b>Boyu kontrol et</b> Aynı silüet mini, diz boyu ya da midi olarak farklı görünür.</li>
<li><b>Üstünde gör</b> Vücut tipi kuralları yalnızca bir başlangıç noktasıdır. En önemlisi senin kendi tercihin.</li>
</ol>
<h2>Silüetleri kendi fotoğrafında karşılaştır</h2>
<p>Hangi şekli sevdiğini öğrenmenin en hızlı yolu birkaçını üstünde görmektir. A kesim, kruvaze ve kloş bir elbisenin ürün fotoğraflarını kaydet ve aynı tam boy fotoğrafla Fashion Try On'a tek tek yükle. Bu sayfadaki kırmızı katlı yazlık elbise gerçek bir sonuç; yan yana konunca beldeki ve hacimdeki farklar açıkça görünür.</p>
<h2>Yaka ve silüet birlikte</h2>
<p>Silüet ve yaka birlikte çalışır. V yaka bol bir A kesim eteği dengeler, kare yaka vücudu saran bir kalem elbiseye yakışır, dik yaka ise bol bir düz kesimle iyi gider. Bir elbise biraz yanlış hissettiriyorsa çoğu zaman sebep alttaki şekil değil yakadır.</p>""",
     faq=[("A kesim ve kloş elbise arasındaki fark nedir?", "A kesim elbise üstten itibaren yavaşça genişler; kloş elbise ise bele kadar vücuda oturur ve sonra daha belirgin şekilde açılarak beli daha çok vurgular."),
          ("Kalem elbise nedir?", "Bel dikişi ya da açılma olmadan omuzdan etek ucuna vücudun hatlarını takip eden terzi işi bir elbise. İş ve resmi gündüz etkinlikleri için klasik bir seçimdir."),
          ("Hangi elbise silüeti daha çok yakışır?", "A kesim ve kruvaze elbiseler en geniş vücut yelpazesine uyar, ama en iyi silüet neyi öne çıkarmak istediğine bağlıdır. Karşılaştırmak için birkaçını kendi fotoğrafında dene."),
          ("Kalem elbise ile düz kesim elbise arasındaki fark nedir?", "Kalem elbise vücudun kıvrımlarına oturur; düz kesim elbise beli belirginleştirmeden omuzlardan dümdüz sarkar.")],
     related=["dresses", "wedding-guest", "skirts"]),

dict(key="mens-virtual-try-on", kind="k3", lang="tr", path="/tr/rehberler/erkekler-icin-sanal-kabin/",
     title="Erkekler İçin Sanal Kabin: Gömlek, Takım, Ceket, Pantolon",
     desc="Erkekler gömlek, takım, ceket ve pantolonları online almadan önce sanal kabinle nasıl önizler: fotoğraf ipuçları, “Male” seçeneği ve sonuçta bakılacaklar.",
     h1="Erkekler için sanal kabin",
     intro="Erkekler de gömlek, takım ve ceketleri online olarak en az herkes kadar alıyor ve aynı sorun geçerli: mankendeki bir ürün fotoğrafı sende nasıl duracağını göstermez. İşte erkek giyiminde sanal kabini nasıl kullanacağın ve gerçekçi sonuçları nasıl alacağın.",
     img="screen-3",
     body="""<h2>Erkek giyiminde neden işe yarar?</h2>
<p>Erkek giyimindeki farklar çoğu zaman inceliklidir: biraz daha geniş bir yaka, lacivertin daha açık bir tonu, göründüğünden daha kalabalık bir kareli desen. Sanal denemenin kendi vücudunda görünür kıldığı tam da bu ayrıntılardır. Özellikle düğün ya da iş görüşmesi için takım, sezon için yeni bir ceket ya da genelde giymediğin renklerde gömlek alırken çok işe yarar.</p>
<h2>Fashion Try On'da nasıl yapılır?</h2>
<ol>
<li><b>“Upload Your Photo”:</b> dik duran, kameraya dönük tam boy bir fotoğraf.</li>
<li><b>“Choose Clothing”:</b> koleksiyona göz at (örneğin “Striped Button-Up”, “Black Formal Shirt” ya da “Checkered Shirt”, ayrıca “Jackets” ve “Pants”) veya herhangi bir mağazadan ürün fotoğrafını yükle.</li>
<li><b>“Select Gender”:</b> sonucun erkek kalıbına göre oluşturulması için “Male”i seç, sonra “Try On Outfit”e dokun.</li>
</ol>
<p>Sonucu Fotoğraflar'a kaydet, ikinci bir görüş almak için paylaş ya da karşılaştırmak için “Try Another Outfit”e dokun.</p>
<h2>Erkekler için fotoğraf ipuçları</h2>
<ol class="checks">
<li><b>Vücudu saran temel katman</b> Sade bir tişört ve dar kot ya da chino. Kapüşonlulardan ve şişme montlardan kaçın.</li>
<li><b>Kollar serbest</b> Vücuttan hafifçe ayrık, cepte ya da kavuşturulmuş değil.</li>
<li><b>Tam boy</b> Ayakkabılarını da kadraja al; takımlarda pantolon boyu ve paçanın ayakkabıya oturuşu önemlidir.</li>
<li><b>Eşit ışık</b> Önündeki bir pencereden gelen gün ışığı en iyisidir.</li>
<li><b>Net kıyafet görseli</b> Gömleğin ya da takımın önden görünümü, ideal olarak bir manken üzerinde ya da düz arka planda.</li>
</ol>
<h2>Parçaya göre bakılacaklar</h2>
<div class="table-scroll"><table>
<tr><th>Parça</th><th>Sonuçta bak</th></tr>
<tr><td>Klasik gömlekler</td><td>Yüzünün yanındaki renk, yaka şekli, çizgi ya da kare boyutu</td></tr>
<tr><td>Günlük gömlekler</td><td>Desen boyutu, içeride ya da dışarıda giyilecek boy, kol boyu</td></tr>
<tr><td>Takım elbiseler</td><td>Renk, yaka genişliği, düğme hizası, ceket boyu</td></tr>
<tr><td>Blazer ve ceketler</td><td>Omuz çizgisi, pantolonun üstündeki boy, açık giyildiğinde nasıl durduğu</td></tr>
<tr><td>Pantolon ve chino'lar</td><td>Paça kesimi (dar, düz, havuç), ayakkabılarınla renk uyumu</td></tr>
<tr><td>Kabanlar</td><td>Boyuna göre uzunluk, takımın üstündeki hacim</td></tr>
</table></div>
<h2>Yardımcı olduğu stil kararları</h2>
<ul>
<li>İlk takım için <b>lacivert mi antrasit mi</b>.</li>
<li>Mülakat gömleği için <b>beyaz mı açık mavi mi</b>.</li>
<li>Günlük giyim için <b>kareli mi düz mü</b> gömlek.</li>
<li>Bahar ceketi için <b>bomber mı, kot ceket mi, gömlek ceket mi</b>.</li>
</ul>
<h2>Kalıp için yine ölçü gerekir</h2>
<p>Sonuç modeli ve rengi gösterir, bir bedenin uyup uymadığını göstermez. Gömlekler için boyun ve kol ölçünü, ceketler için göğüs ve omuz genişliğini, pantolonlar için bel ve iç bacak boyunu ölç. Sonra markanın tablosuyla karşılaştır ve slim, regular ya da classic gibi kalıp adına bak.</p>
<h2>İkinci bir görüş almak</h2>
<p>Pek çok erkek kıyafetlerini tek başına alır ve geri bildirimi ancak sonradan alır. Sipariş vermeden önce bir deneme sonucunu partnerinle ya da bir arkadaşınla paylaşmak, bir rengin ya da kesimin sana yakışıp yakışmadığını kontrol etmenin hızlı bir yoludur; cevap hayır olsa bile hiçbir şey kaybetmezsin.</p>
<p>Özellikle gömleklerde aynı kesimi iki üç renkte art arda dene. Onları kendi yüzünde ve yapında görmek, gerçekten giyeceğin tonu seçmeyi çok kolaylaştırır.</p>""",
     faq=[("Erkekler sanal kabin uygulamalarını kullanabilir mi?", "Evet. Fashion Try On'da 3. adımda “Male”i seçer, ardından koleksiyondan ya da yüklediğin bir ürün fotoğrafından gömlek, ceket, pantolon veya takım denersin."),
          ("Takım elbiseyi online nasıl denerim?", "Tam boy fotoğrafını yükle, 2. adımda takımın ürün görselini yükle, “Male”i seç ve “Try On Outfit”e dokun. Sonra göğüs, omuz ve pantolon ölçülerini beden tablosuyla karşılaştır."),
          ("Erkek sanal denemesi için fotoğrafta ne giymeliyim?", "Sade, vücudu saran bir tişört ve dar kot ya da chino; dik dur, kollar serbest, tüm vücut ve ayakkabılar kadrajda, eşit ışıkta.")],
     related=["suits-blazers", "job-interview", "how-virtual-try-on-works"]),
]

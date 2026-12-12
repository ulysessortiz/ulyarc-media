#!/usr/bin/env python3
"""Cumulative December 2026 visitor enhancement. No remote requests."""
import copy, hashlib, html, json, re, sys
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode, quote
from collections import Counter
import zipfile

root=Path(sys.argv[1] if len(sys.argv)>1 else ".netlify-dist")
archive=Path("ULYARC_HQ_IV_TYPOGRAPHY_VERIFIED_FINAL_NETLIFY_READY.zip")
raw=archive.read_bytes()
assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()=="7b4e156b15f06c72c6d6010fc8e1103a5420b7b5", "Unexpected base archive"
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    original={n:hashlib.sha256(z.read(n)).hexdigest() for n in z.namelist() if not n.endswith("/")}
    for n,h in original.items():
        assert hashlib.sha256((root/n).read_bytes()).hexdigest()==h, n
def read(n): return (root/n).read_text(encoding="utf-8")
def put(n,s):
    p=root/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding="utf-8")
def load(n):return json.loads(read(n))
def save(n,obj):put(n,json.dumps(obj,ensure_ascii=False,indent=2)+"\n")
def esc(s):return html.escape(str(s),quote=True)
def tag(url):
    u=urlsplit(html.unescape(url))
    if not re.fullmatch(r"(?:www\.)?amazon\.[a-z.]+",u.hostname or "",re.I):return url
    q=[(k,v) for k,v in parse_qsl(u.query,keep_blank_values=True) if k.lower()!="tag"]
    q.append(("tag","lanternandspi-20"))
    return urlunsplit((u.scheme,u.netloc,u.path,urlencode(q),u.fragment))
def rec_url(r,es=False):return ("/es" if es else "")+r["path"]

books=[
{"slug":"the-life-we-could-not-rush","title":"The Life We Could Not Rush","subtitle":"","category":"fiction","language":"English","inLanguage":"en","formats":["Kindle","Paperback"],"cover":"","short_en":"A neurodivergent love story about Maya and Elias, the moments that almost pull them apart, and the tenderness of learning to understand each other without rushing.","short_es":"Una historia de amor neurodivergente sobre Maya y Elías, los momentos que casi los separan y la ternura de aprender a comprenderse sin apresurarse.","links":[{"kind":"editions","url":"https://www.amazon.com/dp/B0HFTDXSQS?tag=lanternandspi-20"}]},
{"slug":"youre-late","title":"YOU’RE LATE","subtitle":"One child came home. One child kept the chair.","category":"horror","language":"English","inLanguage":"en","formats":["Kindle","Paperback"],"cover":"","short_en":"Thirty years ago, one child came home. One child kept the chair. Jonah Mercer returns to Old Mill Road and the dark wooden chair marked RESERVED.","short_es":"Hace treinta años, un niño regresó a casa. El otro se quedó con la silla. Jonah Mercer vuelve a Old Mill Road y a una silla de madera marcada RESERVED.","links":[{"kind":"editions","url":"https://www.amazon.com/dp/B0HDWW3DJP?tag=lanternandspi-20"}]}
]
# Each public project is listed in one visitor collection. No private founder tools,
# QA instances, personal/family sites, or unconfirmed APK download links are advertised.
# slug,title,URL,collection,description EN,description ES,language when documented
projects=[
("between-the-pages","Between the Pages","https://blog.ulysessortiz.com/","stories","Essays, reflections and the creative work behind the books.","Ensayos, reflexiones y el trabajo creativo detrás de los libros.","English and Spanish"),
("art-gallery","Art Gallery","https://gallery.ulysessortiz.com/","stories","Explore the author's visual art and creative experiments.","Explora el arte visual y los experimentos creativos del autor.",""),
("casting","CASTING","https://casting.ulysessortiz.com/","stories","A creative encounter with characters and story worlds.","Un encuentro creativo con personajes y mundos narrativos.",""),
("lantern-and-spine","Lantern & Spine","https://lanternandspine.com/","stories","A doorway into books and reader discovery.","Una puerta hacia los libros y el descubrimiento literario.",""),
("uly-wire","ULY WIRE","https://wire.ulysessortiz.com/","news","News and understanding, with English and Spanish editions.","Noticias y comprensión, con ediciones en inglés y español.","English and Spanish"),
("the-unknown","The Unknown","https://unknown.nightvendorhorror.com/","news","Investigative exploration of unexplained stories and intriguing questions.","Exploración investigativa de historias inexplicadas y preguntas intrigantes.","English and Spanish"),
("memorama","Memorama","https://memorama.ulysessortiz.com/","play","A matching-card memory game and a creative break.","Un juego de memoria con cartas para una pausa creativa.",""),
("ulys-bingo-night","Uly’s Bingo Night","https://bingo.ulysessortiz.com/","play","Digital bingo for friendly shared play.","Bingo digital para disfrutar y jugar en compañía.",""),
("shadow-house","Shadow House","https://shadowhouse.nightvendorhorror.com/","shadow","An interactive horror world where suspense is part of the experience.","Un mundo de terror interactivo donde el suspenso es parte de la experiencia.",""),
("tic-tac-toe","Tic-Tac-Toe Bonanza","https://tictactoe.ulysessortiz.com/","play","A playful take on a familiar game.","Una versión divertida de un juego conocido.",""),
("house-of-strange-arts","House of Strange Arts","https://strangearts.nightvendorhorror.com/","shadow","Explore a Night Vendor creative world of strange arts.","Explora un mundo creativo de artes extrañas de Night Vendor.",""),
("subject-zero","Subject Zero","https://subjectzero.nightvendorhorror.com/","shadow","The Night Vendor audio and podcast doorway.","La puerta de audio y pódcast de Night Vendor.",""),
("library-of-many-doors","Library of Many Doors","https://library.ulysessortiz.com/","learn","Explore a library of learning and discovery.","Explora una biblioteca de aprendizaje y descubrimiento.",""),
("findforward","FindForward","https://findforward.ulysessortiz.com/","learn","A practical doorway for opportunity and discovery.","Una puerta práctica hacia oportunidades y descubrimientos.",""),
("california-notary-academy","California Notary Academy","https://notarylab.ulysessortiz.com/","learn","Explore educational resources for the California notary journey.","Explora recursos educativos para el camino notarial en California.",""),
("uly-coupons","Uly Coupons","https://coupons.ulysessortiz.com/","learn","Discover the coupon and savings project.","Descubre el proyecto de cupones y ahorro.",""),
("dayfind","DayFind","https://dayfind.ulysessortiz.com/","learn","A practical digital project for everyday organization.","Un proyecto digital práctico para la organización cotidiana.",""),
("living-mirror-church","The Living Mirror Church","https://church.ulysessortiz.com/","reflect","Explore the Living Mirror faith and community doorway.","Explora la puerta de fe y comunidad de Living Mirror.",""),
("la-senda","La Senda","https://lasenda.thewayofthelivingmirror.com/","reflect","A route for spiritual exploration and reflection.","Un camino de exploración espiritual y reflexión.",""),
("kindrafind","KINDRAFind","https://kindrafind.ulysessortiz.com/","reflect","A community-centered digital project.","Un proyecto digital centrado en la comunidad.",""),
("morningstar","Morningstar","https://morningstar.ulysessortiz.com/","reflect","A gentle space for wonder and personal reflection.","Un espacio sereno para el asombro y la reflexión personal.",""),
("bible-study","Bible Study","https://biblestudy.ulysessortiz.com/","reflect","Explore the Bible study website.","Explora el sitio de estudio bíblico.",""),
("living-mirror","The Living Mirror","https://thewayofthelivingmirror.com/","reflect","A creative house for reflection and connection.","Una casa creativa para la reflexión y la conexión.",""),
("avenelle","AVENELLE","https://avenelle.neuroverseworks.com/","learn","Explore NeuroVerse Works’ health and wellness project. Not medical care.","Explora el proyecto de salud y bienestar de NeuroVerse Works. No sustituye la atención médica.",""),
("farodrafts","FaroDrafts","https://farodrafts.mesaoficio.com/","learn","Explore the MesaOficio drafting project.","Explora el proyecto de redacción de MesaOficio.",""),
("memory-premiere-studio","Memory Premiere Studio","https://memorypremierstudio.ulysessortiz.com/","stories","A creative doorway for memory and storytelling.","Una puerta creativa para la memoria y la narración.",""),
("ulyarc-market","ULYARC Market","https://market.ulyarcmedia.com/","learn","Explore the market research project. Not financial advice.","Explora el proyecto de investigación de mercados. No es asesoría financiera.",""),
]
groups=[
("stories","Books, art & storytelling","Libros, arte y narrativa","Read, create, and meet the imagination behind the work.","Lee, crea y conoce la imaginación detrás de las obras."),
("news","News & investigation","Noticias e investigación","Follow questions, context and independent curiosity.","Sigue preguntas, contexto y curiosidad independiente."),
("play","Games & interactive experiences","Juegos y experiencias interactivas","Step into a world and participate.","Entra en un mundo y participa."),
("shadow","Horror & the unexplained","Terror y lo inexplicable","Enter the darker side of the creative universe.","Entra en el lado oscuro del universo creativo."),
("learn","Learning, tools & opportunity","Aprendizaje, herramientas y oportunidades","Find practical routes for learning and everyday life.","Encuentra caminos prácticos para aprender y vivir el día a día."),
("reflect","Faith, reflection & community","Fe, reflexión y comunidad","Discover spaces for meaning and connection.","Descubre espacios de sentido y conexión.")
]
records=load("data/house-records.json")
registry=load("data/ulyarc-ecosystem-registry.json")
assert len(records)==41 and sum(r["category"]=="Book" for r in records)==30
assert len(registry["publishedCatalog"]["books"])==30
base=copy.deepcopy(records)
assert len({r["id"] for r in records})==len(records)
rights="This House record maintains creator, rights, destination, and status information as stated in the individual record. It does not create copyright, constitute a government registration, certify legal title, or grant permission to use the work."
def common(id,title,category,medium,language,status,url,purpose,path):
    return dict(id=id,title=title,creator="Ulysess Ortiz",category=category,medium=medium,language=language,status=status,official=url,purpose=purpose,rightsAvailability="Inquiry required",path=path,rightsHolder="Ulysess Ortiz",recordAdministrator="ULYARC MEDIA",provenanceStatus="Creator and rights information maintained in the ULYARC MEDIA records hub",publicLicense="None granted by this public record.",rightsNotice=rights,recordReview="2026-12-11")
new_books=[]
for i,b in enumerate(books,31):
    r=common(f"UH-BK-{i:04d}",b["title"],"Book","Literary romance" if i==31 else "Supernatural horror novel","English","Published",b["links"][0]["url"],b["short_en"],"/house/books/"+b["slug"]+"/")
    r.update(formats=b["formats"],identifier=b["links"][0]["url"].split("/dp/")[1].split("?")[0],featured=i==31)
    # Do not present UlyArc as the publisher or assign an unverified ISBN/imprint.
    new_books.append(r)
    registry["publishedCatalog"]["books"].insert(i-31,b)
for r in records:
    if r.get("featured"):r["featured"]=False
records=new_books+records
new_web=[]
for i,(slug,title,url,group,en,es,lang) in enumerate(projects,12):
    r=common(f"UH-WB-{i:04d}",title,"Web Property","Website",lang or "Not specified","Live",url,en,"/house/web-properties/"+slug+"/")
    r.update(visitorCollection=group,purpose_es=es)
    if slug=="uly-wire":r["editions"]=[{"language":"English","url":url},{"language":"Español","url":"https://es.wire.ulysessortiz.com/"}]
    new_web.append(r)
records+=new_web
registry["updatedISO"]="2026-12-11T23:00:00-08:00"
registry["publishedCatalog"]["publishedBookCount"]=32
# Preserve category structure, update totals if it is count-based.
cats=registry["publishedCatalog"].get("categories")
if isinstance(cats,dict):
    for k,v in cats.items():
        if isinstance(v,dict):
            count=sum(b.get("category")==k for b in registry["publishedCatalog"]["books"])
            v["room_intro_en"]=str(count)+" published works. "+v.get("desc_en","")
            v["room_intro_es"]=str(count)+" obras publicadas. "+v.get("desc_es","")
        elif isinstance(v,int):cats[k]=sum(b.get("category")==k for b in registry["publishedCatalog"]["books"])
if isinstance(registry.get("derivedViews",{}).get("nightVendorPublishedHorror"),list):
    v=registry["derivedViews"]["nightVendorPublishedHorror"]
    if v and isinstance(v[0],dict) and "slug" in v[0]:v.append(books[1])
registry["ulyarcHouseRecords"]["bookRecordCount"]=32
registry["ulyarcHouseRecords"]["webPropertyRecordCount"]=len([r for r in records if r["category"]=="Web Property"])
registry["purpose"]="Shared public records dataset. The House is synchronized with the December 11 Author House published catalog and retains professional information and inquiry routing."
# Retain all prior legal/creator records, original IDs, status and URLs.
assert len({r["id"] for r in records})==len(records)
assert len({r["path"] for r in records})==len(records)
for r in records:
    if r["category"]=="Book":r["official"]=tag(r["official"])
for b in registry["publishedCatalog"]["books"]:
    for link in b.get("links",[]):
        if "url" in link:link["url"]=tag(link["url"])
save("data/house-records.json",records);save("data/ulyarc-ecosystem-registry.json",registry)
integrity=load("data/house-registry-integrity.json")
integrity.update(recordsSha256=hashlib.sha256((root/"data/house-records.json").read_bytes()).hexdigest(),recordCount=len(records),reviewed="2026-12-11",note="Cumulative visitor and catalog synchronization; original records preserved.")
save("data/house-registry-integrity.json",integrity)

# All new pages reuse the existing, original site shell and retain header/footer,
# navigation and rights framework. No CSS-inline or new network permissions.
def shell(template,path,title,desc,main,es):
    s=read(template)
    old="/"+template.removesuffix("index.html")
    # Update current-page and language-switch URLs, not related navigation paths.
    s=s.replace(old,path)
    old_other=old.removeprefix("/es") if es else "/es"+old
    new_other=path.removeprefix("/es") if es else "/es"+path
    s=s.replace(old_other,new_other)
    s=re.sub(r"<title>.*?</title>","<title>"+esc(title)+" | ULYARC MEDIA</title>",s,count=1,flags=re.S)
    for key in ("description","og:description","twitter:description","og:title","twitter:title"):
        val=title+" | ULYARC MEDIA" if "title" in key else desc
        s=re.sub(r'<meta\b(?=[^>]*(?:name|property)="'+re.escape(key)+r'")[^>]*>',lambda m:'<meta '+('name' if key=="description" or key.startswith("twitter") else 'property')+'="'+key+'" content="'+esc(val)+'"/>',s,count=1)
    s=re.sub(r'<script type="application/ld\+json">.*?</script>','',s,flags=re.S)
    s=re.sub(r"<main\b.*?</main>",lambda m:main,s,count=1,flags=re.S)
    return s
def t(es,en,sp):return sp if es else en
def paid(url,label,es):
    return '<a class="button secondary" href="'+esc(url)+'" rel="sponsored noopener noreferrer" target="_blank">'+esc(label)+' <small>'+t(es,"(paid link)","(enlace pagado)")+'</small></a>'
def disclosure(es):return '<p class="mini-legal affiliate-disclosure">'+t(es,"Amazon links are paid links. As an Amazon Associate I earn from qualifying purchases.","Los enlaces de Amazon son enlaces pagados. Como afiliado de Amazon, gano por compras que califican.")+'</p>'
def action(url,label):return '<a class="button secondary" href="'+esc(url)+'">'+esc(label)+'</a>'
def record_page(r,desc,es):
    p=rec_url(r,es); prefix="/es" if es else ""; book=r["category"]=="Book"
    label=t(es,"Book record","Registro de libro") if book else t(es,"Web property record","Registro de sitio web")
    catpath=prefix+("/house/books/" if book else "/house/web-properties/")
    title=r["title"]; row=lambda a,b:'<div class="record-row"><dt>'+esc(a)+'</dt><dd>'+esc(b)+'</dd></div>'
    rows=row("House Record ID",r["id"])+row(t(es,"Creator","Creador"),r["creator"])+row(t(es,"Public status","Estado público"),t(es,"Published","Publicado") if book else t(es,"Live","En línea"))+row(t(es,"Last reviewed","Última revisión"),"2026-12-11")
    if book:rows+=row(t(es,"Known formats","Formatos conocidos"),", ".join(r["formats"]))+row(t(es,"Edition reference (stored ASIN)","Referencia de edición (ASIN guardado)"),r["identifier"])+row(t(es,"Publishing information","Información editorial"),t(es,"Independently released by the author; no unverified publisher or ISBN imprint is asserted.","Publicado de forma independiente por el autor; no se afirma una editorial ni un sello ISBN sin verificar."))
    rows+=row(t(es,"Rights availability","Disponibilidad de derechos"),t(es,"Professional inquiry required","Consulta profesional requerida"))
    links=paid(r["official"],t(es,"View editions on Amazon","Ver ediciones en Amazon"),es) if book else action(r["official"],t(es,"Visit the official project","Visitar el proyecto oficial"))
    if r.get("editions"):links=action(r["editions"][0]["url"],"English")+action(r["editions"][1]["url"],"Español")
    inquiry=prefix+"/business/contact/?record="+quote(r["id"])+"&title="+quote(title)+"&category="+quote("Publishing Rights" if book else "Licensing")+"#inquiry-form"
    return '<main class="page-shell" data-room="house" id="main-content"><nav class="breadcrumbs" aria-label="'+t(es,"Breadcrumb","Ruta de navegación")+'"><a href="'+prefix+'/house/">The House</a> / <a href="'+catpath+'">'+t(es,"Record index","Índice de registros")+'</a></nav><header class="page-hero"><p class="eyebrow">'+label+' · '+r["id"]+'</p><h1>'+esc(title)+'</h1><p class="lede">'+esc(desc)+'</p></header><div class="record-layout"><article class="prose"><h2>'+t(es,"About the work","Sobre la obra")+'</h2><p>'+esc(desc)+'</p><dl class="record-table">'+rows+'</dl><section class="record-rights-notice"><h2>'+t(es,"Public record ≠ public license","Registro público ≠ licencia pública")+'</h2><p>'+t(es,"This informational record maintains creator, status and destination information supplied for the work. It does not establish legal ownership, create copyright, replace government registration, certify legal title or grant a license. Qualified inquiries are reviewed individually.","Este registro informativo conserva los datos de creación, estado y destino de la obra. No establece titularidad legal, crea derechos de autor, sustituye el registro gubernamental, certifica titularidad ni concede una licencia. Las consultas profesionales se revisan individualmente.")+'</p><a href="'+prefix+'/house/rights-and-provenance/">'+t(es,"Rights and provenance","Derechos y procedencia")+'</a></section></article><aside class="side-card"><p class="eyebrow">'+r["id"]+'</p><h2>'+t(es,"Explore the work","Explora la obra")+'</h2><div class="record-actions">'+links+action(inquiry,t(es,"Make a rights inquiry","Consultar derechos"))+action(prefix+"/explore/",t(es,"Explore the creative world","Explorar el universo creativo"))+'</div></aside></div>'+(disclosure(es) if book else '')+'</main>'
for es in (False,True):
    prefix="es/" if es else ""
    for r,b in zip(new_books,books):
        n=rec_url(r,es).lstrip("/")+"index.html";desc=b["short_es" if es else "short_en"]
        put(n,shell(prefix+"house/books/la-ultima-ruta-de-mercy-ridge/index.html",rec_url(r,es),r["title"],desc,record_page(r,desc,es),es))
    for r in new_web:
        desc=r["purpose_es" if es else "purpose"]
        put(rec_url(r,es).lstrip("/")+"index.html",shell(prefix+"house/web-properties/a-story-stays/index.html",rec_url(r,es),r["title"],desc,record_page(r,desc,es),es))
# Add no-script routes to all House category pages and the combined browser.
for es in (False,True):
    prefix="es/" if es else ""
    for part,added in [("house/",new_books+new_web),("house/books/",new_books),("house/web-properties/",new_web)]:
        n=prefix+part+"index.html";s=read(n)
        li=''.join('<li><a href="'+rec_url(r,es)+'">'+esc(r["id"]+" · "+r["title"])+'</a></li>' for r in added)
        # Original TriuneShelf record was present but omitted from one static index.
        if part=="house/web-properties/" and "UH-WB-0008" not in s:
            r=next(x for x in base if x["id"]=="UH-WB-0008")
            li+='<li><a href="'+rec_url(r,es)+'">'+esc(r["id"]+" · "+r["title"])+'</a></li>'
        if re.search(r"<noscript>.*?</ul>",s,re.S):
            s=re.sub(r"(<noscript>.*?)(</ul>)",lambda m:m[1]+li+m[2],s,count=1,flags=re.S)
        else:s=s.replace("</main>",'<noscript><ul>'+li+'</ul></noscript></main>',1)
        put(n,s)
# Synchronize embedded fallback, keep filter behavior and correct Spanish record routes.
s=read("assets/js/house.js")
s,n=re.subn(r"const embeddedRecords = \[.*?\];",lambda m:"const embeddedRecords = "+json.dumps(records,ensure_ascii=False,separators=(",",":"))+";",s,count=1,flags=re.S);assert n==1
s=s.replace("const root = document.querySelector", "const spanish = document.documentElement.lang === 'es';\n  const root = document.querySelector",1)
s=s.replace('href="'+chr(36)+'{esc(record.path)}"', 'href="'+chr(36)+"{esc((spanish?'/es':'')+record.path)}"+'"')
s=s.replace('View House record →',chr(36)+"{spanish?'Ver registro →':'View House record →'}")
put("assets/js/house.js",s)
# Visitor discovery page: clear sections, actual descriptive editorial text,
# no letter-placeholder graphics, no invented project screenshots.
old_groups={"UH-WB-0001":"stories","UH-WB-0002":"learn","UH-WB-0003":"shadow","UH-WB-0004":"learn","UH-WB-0005":"stories","UH-WB-0006":"stories","UH-WB-0007":"play","UH-WB-0008":"stories","UH-WB-0009":"reflect","UH-WB-0010":"shadow","UH-WB-0011":"shadow"}
old_desc={
"UH-WB-0001":("Meet Ulysess Ortiz and explore his books, author news and projects.","Conoce a Ulysess Ortiz y explora sus libros, noticias y proyectos."),
"UH-WB-0002":("The house of human development, learning and creative technology.","La casa del desarrollo humano, el aprendizaje y la tecnología creativa."),
"UH-WB-0003":("The home of horror fiction and unsettling story worlds.","La casa de la ficción de terror y los mundos inquietantes."),
"UH-WB-0004":("Explore the MesaOficio professional tools ecosystem.","Explora el ecosistema de herramientas profesionales de MesaOficio."),
"UH-WB-0005":("A living wall of real human stories.","Un muro vivo de historias humanas reales."),
"UH-WB-0006":("Enter the Luminous Between creative world.","Entra en el mundo creativo de The Luminous Between."),
"UH-WB-0007":("A small lounge for playful discoveries.","Una pequeña sala para descubrimientos lúdicos."),
"UH-WB-0008":("Discover the TriuneShelf library.","Descubre la biblioteca TriuneShelf."),
"UH-WB-0009":("Explore the Human Constellation project.","Explora el proyecto Human Constellation."),
"UH-WB-0010":("Enter a Night Vendor horror experience.","Entra en una experiencia de terror de Night Vendor."),
"UH-WB-0011":("Discover a Night Vendor interactive world.","Descubre un mundo interactivo de Night Vendor.")
}
for es in (False,True):
    pre="/es" if es else ""; prefix=pre.lstrip("/")+"/" if es else ""
    routes='<nav class="visitor-jumps" aria-label="'+t(es,"Project collections","Colecciones de proyectos")+'">'+''.join('<a href="#'+g+'">'+esc(sp if es else en)+'</a>' for g,en,sp,_,_ in groups)+'</nav>'
    sections=[]
    for g,en,sp,desc,desc_es in groups:
        items=[]
        for r in [x for x in records if x["category"]=="Web Property" and (x.get("visitorCollection") or old_groups.get(x["id"]))==g]:
            d=r.get("purpose_es" if es else "purpose") if r in new_web else old_desc[r["id"]][int(es)]
            links=action(r["official"],t(es,"Visit website ↗","Visitar sitio ↗"))
            if r.get("editions"):links=action(r["editions"][0]["url"],"English ↗")+action(r["editions"][1]["url"],"Español ↗")
            items.append('<article class="visitor-project"><p class="eyebrow">'+esc(urlsplit(r["official"]).netloc)+'</p><h3>'+esc(r["title"])+'</h3><p>'+esc(d)+'</p><div class="visitor-links">'+links+'<a class="text-link" href="'+rec_url(r,es)+'">'+t(es,"House record","Registro")+'</a></div></article>')
        sections.append('<section class="visitor-collection" id="'+g+'"><header><p class="eyebrow">'+t(es,"Explore the network","Explora la red")+'</p><h2>'+esc(sp if es else en)+'</h2><p>'+esc(desc_es if es else desc)+'</p></header><div class="visitor-project-grid">'+''.join(items)+'</div></section>')
    title=t(es,"Find your next world","Encuentra tu próximo mundo")
    desc=t(es,"One creative network, many different ways to enter. Follow a story, play, learn, investigate, or find a place to reflect.","Una red creativa, muchas maneras de entrar. Sigue una historia, juega, aprende, investiga o encuentra un espacio de reflexión.")
    main='<main class="page-shell visitor-page" id="main-content" data-room="house"><header class="page-hero"><p class="eyebrow">ULYARC MEDIA · '+t(es,"Creative network","Red creativa")+'</p><h1>'+title+'</h1><p class="lede">'+desc+'</p><div class="visitor-links">'+action(pre+"/house/books/",t(es,"Explore all 32 books","Explora los 32 libros"))+action(pre+"/business/",t(es,"Professional information","Información profesional"))+'</div></header>'+routes+''.join(sections)+'</main>'
    put(prefix+"explore/index.html",shell(prefix+"house/web-properties/index.html",pre+"/explore/",title,desc,main,es))
    # Make homepage's first choices clear and concise. Keep existing constellation,
    # creative divisions, status, and legal content below the new introduction.
    n=prefix+"index.html";s=read(n)
    block='<section class="visitor-entry page-width" id="visitor-entry"><header><p class="eyebrow">'+t(es,"Start here","Comienza aquí")+'</p><h2>'+t(es,"What brings you here?","¿Qué te trae por aquí?")+'</h2><p>'+t(es,"Discover the work of Ulysess Ortiz. Choose your own route through the creative headquarters.","Descubre la obra de Ulysess Ortiz. Elige tu propio recorrido por la sede creativa.")+'</p></header><div class="visitor-entry-grid">'
    cards=[
    ("01",t(es,"Find your next story","Encuentra tu próxima historia"),t(es,"32 books, the latest releases and the author’s world.","32 libros, los últimos lanzamientos y el mundo del autor."),pre+"/house/books/",t(es,"Browse books →","Explorar libros →")),
    ("02",t(es,"Explore the creative network","Explora la red creativa"),t(es,"Games, journalism, art, learning, horror and reflective experiences.","Juegos, periodismo, arte, aprendizaje, terror y experiencias de reflexión."),pre+"/explore/",t(es,"Find a world →","Encontrar un mundo →")),
    ("03",t(es,"Work with the creator","Trabaja con el creador"),t(es,"Professional inquiries, rights, licensing and the studio.","Consultas profesionales, derechos, licencias y el estudio."),pre+"/business/",t(es,"Professional routes →","Rutas profesionales →"))]
    for num,title,desc,url,cta in cards:
        block+='<a class="visitor-route" href="'+url+'"><span>'+num+'</span><h3>'+title+'</h3><p>'+desc+'</p><b>'+cta+'</b></a>'
    block+='</div><div class="visitor-latest"><p class="eyebrow">'+t(es,"New in the author’s world","Novedades del mundo del autor")+'</p>'
    for r,b in zip(new_books,books):
        block+='<article><div><h3>'+esc(r["title"])+'</h3><p>'+esc(b["short_es" if es else "short_en"])+'</p><small>Kindle · Paperback</small></div><div class="visitor-links">'+action(rec_url(r,es),t(es,"Read about the book","Conoce el libro"))+paid(r["official"],t(es,"View editions","Ver ediciones"),es)+'</div></article>'
    block+=disclosure(es)+'</div></section>'
    # Put visitor route immediately after the cinematic hero, before status.
    s,nsub=re.subn(r'(<section\b[^>]*id="current-status"[^>]*>)',lambda m:block+m[0],s,count=1);assert nsub==1
    s=s.replace("Newest release · UlyArc Publishing book brand/imprint","From the catalog · UlyArc Publishing book brand/imprint")
    hero='<div class="hero-actions reveal">'+action(pre+"/house/books/",t(es,"Discover the books","Descubre los libros"))+action(pre+"/explore/",t(es,"Explore the creative worlds","Explora los mundos creativos"))+'<a class="text-link" href="'+pre+'/business/rights-and-licensing/">'+t(es,"Professional inquiries","Consultas profesionales")+' ↗</a></div>'
    s=re.sub(r'<div class="hero-actions reveal">.*?</div>',lambda m:hero,s,count=1,flags=re.S)

    s=s.replace("Lanzamiento más reciente","Del catálogo").replace("Nuevo lanzamiento · UlyArc Publishing","Del catálogo · UlyArc Publishing")
    put(n,s)
    # Add a clear discovery route within existing central pages, without duplication of project listings.
    for part in ("house/","house/books/","house/web-properties/","originals/","publishing/","site-map/","company-and-press/current-slate/"):
        n=prefix+part+"index.html";s=read(n)
        block='<section class="visitor-crosslink"><div><p class="eyebrow">'+t(es,"Explore further","Explora más")+'</p><h2>'+t(es,"The creative network","La red creativa")+'</h2><p>'+t(es,"Discover the author’s websites, games, journalism, art and other public projects.","Descubre los sitios del autor, juegos, periodismo, arte y otros proyectos públicos.")+'</p></div>'+action(pre+"/explore/",t(es,"Explore projects →","Explorar proyectos →"))+'</section>'
        s=s.replace("</main>",block+"</main>",1)
        put(n,s)
# Make the new visitor page discoverable through every existing primary navigation:
# inject a small dedicated link only where the existing desktop/mobile links are not altered.
css="""/* December 2026 visitor-first editorial enhancement */
.visitor-entry{padding:clamp(2rem,5vw,4.5rem) 0;scroll-margin-top:6rem}
.visitor-entry header,.visitor-collection header{max-width:48rem;margin-bottom:1.4rem}
.visitor-entry h2,.visitor-collection h2{font-size:clamp(1.65rem,3vw,2.7rem);line-height:1.15;margin:.4rem 0 .7rem}
.visitor-entry p,.visitor-page p,.visitor-crosslink p{line-height:1.6;overflow-wrap:anywhere}
.visitor-entry-grid,.visitor-project-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1rem}
.visitor-route,.visitor-project{min-width:0;display:flex;flex-direction:column;padding:clamp(1.1rem,2.4vw,1.8rem);border:1px solid rgba(204,180,136,.26);border-top:2px solid #a68a61;background:linear-gradient(145deg,#191a20,#101116);color:#f0ece5;text-decoration:none}
.visitor-route:hover,.visitor-route:focus-visible{border-color:#d0b78a;background:#202128}
.visitor-route>span{font-family:monospace;color:#d0b78a;font-size:.85rem;letter-spacing:.12em}
.visitor-route h3,.visitor-project h3{font-size:clamp(1.12rem,1.7vw,1.45rem);line-height:1.2;margin:.8rem 0 .5rem}
.visitor-route p,.visitor-project p{color:#c6c2be;margin:0 0 1rem}
.visitor-route b,.visitor-project .text-link{color:#dbc097;margin-top:auto}
.visitor-latest{margin-top:2.5rem;border-top:1px solid #53483a;padding-top:1.5rem}
.visitor-latest article{display:grid;grid-template-columns:minmax(0,1fr) minmax(10rem,auto);gap:1.2rem;align-items:center;border-bottom:1px solid #353239;padding:1.1rem 0}
.visitor-latest h3{font-size:clamp(1.15rem,2.4vw,1.65rem);margin:0 0 .4rem}
.visitor-latest small{color:#d5bd97}
.visitor-links{display:flex;flex-wrap:wrap;gap:.65rem;align-items:center;min-width:0}
.visitor-links .button{white-space:normal;max-width:100%;min-height:44px;overflow-wrap:anywhere;text-align:center}
.visitor-project .visitor-links{margin-top:auto}
.visitor-project .eyebrow{color:#d1b68a;font-size:.7rem;letter-spacing:.06em}
.visitor-project-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
.visitor-collection{margin:2.5rem 0;scroll-margin-top:6rem}
.visitor-jumps{display:flex;flex-wrap:wrap;gap:.5rem;border-top:1px solid #504638;border-bottom:1px solid #504638;padding:1rem 0;margin:1rem 0}
.visitor-jumps a{padding:.65rem .8rem;color:#e5d3b4;border:1px solid #514638;text-decoration:none}
.visitor-jumps a:focus-visible,.visitor-jumps a:hover{background:#26232a}
.visitor-crosslink{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:1rem;margin:2rem 0;padding:1.3rem;border-top:1px solid #9c8057;border-bottom:1px solid #3a3530}
.visitor-crosslink>div{max-width:45rem}
.visitor-crosslink h2{margin:.4rem 0;font-size:1.5rem}
.visitor-page{min-width:0}
.visitor-primary-link{display:inline-flex;align-items:center;gap:.4rem;padding:.6rem;color:#e2cb9f;font-size:.87rem}
@media(max-width:760px){.visitor-entry-grid,.visitor-project-grid{grid-template-columns:1fr}.visitor-latest article{grid-template-columns:1fr}.visitor-entry{width:calc(100% - 2rem);margin:auto}.visitor-route,.visitor-project{padding:1.15rem}.visitor-collection{margin:2rem 0}.visitor-links .button{max-width:100%}}
@media(prefers-reduced-motion:reduce){.visitor-route,.visitor-project,.visitor-jumps a{transition:none!important}}
"""
put("assets/css/visitor-2026.css",css)
# Preserve all existing navigation, with explicit discovery in the mobile menu.
for page in root.rglob("*.html"):
    n=page.relative_to(root).as_posix()
    es=n.startswith("es/")
    pre="/es" if es else ""
    s=read(n)
    start=s
    pattern=r'(<nav class="menu-nav">)'
    s=re.sub(pattern,lambda m:m[0]+'<a href="'+pre+'/explore/">'+t(es,"Explore projects","Explorar proyectos")+'</a><a href="'+pre+'/house/books/">'+t(es,"All books","Todos los libros")+'</a>',s,count=1)
    if n in ("index.html","es/index.html","explore/index.html","es/explore/index.html"):
        # Desktop primary menu retains all five original destinations in the other rooms;
        # on discovery/home, replace Work label with a clearer project entry and keep Work in menu.
        s=re.sub(r'(<nav[^>]*class="desktop-nav">\s*)<a href="[^"]*originals/">[^<]*</a>',lambda m:m[1]+'<a href="'+pre+'/explore/">'+t(es,"Explore","Explorar")+'</a>',s,count=1)
    if s!=start:put(n,s)
# Use the existing shared site.css import mechanism rather than adding any inline style.
# CSS imports must precede declarations; the new file is same-origin.
s=read("assets/css/site.css")
if s.startswith('@charset'): pos=s.index(";")+1;s=s[:pos]+'\n@import url("/assets/css/visitor-2026.css");\n'+s[pos:]
else:s='@import url("/assets/css/visitor-2026.css");\n'+s
put("assets/css/site.css",s)
# Normalize visible Amazon URLs as strings only. Preserve encoding style,
# existing affiliate disclosures, non-Amazon destinations and all other bytes.
amazon_re=re.compile(r'https?://(?:www\.)?amazon\.[a-z.]+/[^\s"\'<>\\]+',re.I)
links_checked=0
for p in root.rglob("*"):
    if not p.is_file() or p.suffix.lower() not in (".html",".js",".json"):continue
    n=p.relative_to(root).as_posix();s=read(n)
    def norm(m):
        global links_checked
        v=m[0]
        if not re.search(r'/(?:dp/|gp/product/|s\?)',v):return v
        links_checked+=1
        if parse_qsl(urlsplit(html.unescape(v)).query).count(("tag","lanternandspi-20"))==1 and len([k for k,vv in parse_qsl(urlsplit(html.unescape(v)).query) if k.lower()=="tag"])==1:return v
        out=tag(v)
        return out.replace("&","&amp;") if "&amp;" in v or p.suffix==".html" else out
    new=amazon_re.sub(norm,s)
    if new!=s:put(n,new)
# Integrity checks: no deletion, every record has bilingual pages, all original
# records preserved, all project destinations distinct, no retail requests.
assert all((root/n).exists() for n in original)
for r in records:
    for es in (False,True):assert (root/(rec_url(r,es).lstrip("/")+"index.html")).is_file(),r["id"]
    if r["category"]=="Book":
        assert [v for k,v in parse_qsl(urlsplit(r["official"]).query) if k=="tag"]==["lanternandspi-20"],r["title"]
assert len([r for r in records if r["category"]=="Book"])==32
assert len({urlsplit(r["official"]).netloc+urlsplit(r["official"]).path.rstrip("/") for r in records if r["category"]=="Web Property"})==len([r for r in records if r["category"]=="Web Property"])
for es in (False,True):
    pre="/es" if es else "";p=root/(pre.lstrip("/")+"/explore/index.html").lstrip("/")
    s=p.read_text()
    for r in records:
        if r["category"]=="Web Property":assert s.count('href="'+rec_url(r,es)+'"')==1,(r["id"],es)
    assert (root/(pre.lstrip("/")+"/index.html").lstrip("/")).read_text().count('id="visitor-entry"')==1
for n in ("_headers","_redirects","site.webmanifest"):
    assert hashlib.sha256((root/n).read_bytes()).hexdigest()==original[n],n
changed=[n for n,h in original.items() if hashlib.sha256((root/n).read_bytes()).hexdigest()!=h]
added=sorted(p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() and p.relative_to(root).as_posix() not in original)
audit={"base_archive_git_blob":"7b4e156b15f06c72c6d6010fc8e1103a5420b7b5","original_files":len(original),"original_files_unchanged":len(original)-len(changed),"modified_files":changed,"added_files":added,"deleted_files":0,"books":32,"web_properties":len([r for r in records if r["category"]=="Web Property"]),"amazon_url_string_checks":links_checked,"amazon_requests":0,"checks":"archive integrity; retained original paths; unique IDs/paths/destinations; bilingual record pages; affiliate tags; one project listing per language; preserved headers, redirects and manifest","note":"Automated source checks only. Browser, live project destinations and production publication require separate verification."}
save("data/visitor-release-audit.json",audit)
print(json.dumps(audit,ensure_ascii=False,indent=2))

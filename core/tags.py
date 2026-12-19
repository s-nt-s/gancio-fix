from types import MappingProxyType
import re

re_sp = re.compile(r"\s+")


def mkReTag(*args: str):
    arr: list[str] = []
    for a in map(str.strip, args):
        if a:
            arr.append(r"[\-\s_]*".join(a.split()))
    r = r"^\s*(" + "|".join(arr) + r")\s*$"
    return re.compile(r, flags=re.I)


def mkDataReTag(*args: str):
    data: dict[str, re.Pattern] = {}
    for k in args:
        v = k.lower()
        for x in (
            r"[aá]",
            r"[eé]",
            r"[ií]",
            r"[oó]",
            r"[uú]",
        ):
            v = re.sub(x, x, v)
        data[k] = mkReTag(v)
    return data


def find_tags(tag: str):
    ok: list[str] = []
    for k, v in TAGS.items():
        if v.match(tag):
            ok.append(k)
    return tuple(ok)


def normalize_tag(*tags: str):
    ok: list[str] = []
    for t in map(str.strip, tags):
        for x in re.split(r"\s+[@#]\s*", t):
            x = re_sp.sub(" ", x).lstrip(" #@").strip()
            if len(x) == 0 or RM_TAG.match(x):
                continue
            match = find_tags(x)
            if match:
                for o in match:
                    if o not in ok and not RM_TAG.match(o):
                        ok.append(o)
                continue
            if (" " in x and x == x.upper()) or x == x.lower():
                x = x.capitalize()
            if x not in ok and not RM_TAG.match(x):
                ok.append(x)
    return tuple(ok)


RM_TAG = mkReTag(
    r"Acto P[úu]blico",
    r"Acto Informativo",
    r"CS Vicente Soldevilla"
    r"CSO Atalaya",
    r"Getafe",
    r"Moratalaz",
    r"sierra Oeste",
    r"Arganzuela",
    r"ciudad lineal"
    r"Acci[oó]n",
    r"Valle[ck]as",
    r"Intensivo",
    r"Evento Semanal",
    r"Tetu[aá]n",
    r"Madrid",
    r"Luchas?",
    r"M[oó]stoles",
    r"Programaci[oó]n actividades",
    r"Programaci[oó]n",
    r"Pequeño Cine Estudio"
)

TAGS = MappingProxyType({**{
    "Recaudación": mkReTag(
        r"Recaudaci[oó]n( para las victimas)?",
    ),
    "Santuario de animales": mkReTag(
        r"Santuarios?",
        r"Santuarios? de animales"
    ),
    "Sin poli": mkReTag(
        "(Red )?Sin poli",
    ),
    "Online": mkReTag(
        r"Campaña Online"
    ),
    "Renta básica universal": mkReTag(
        r"Renta b[aá]sica universal( e incondicional)?",
        r"RBUI?"
    ),
    "CSO La Rosa": mkReTag(
        "CSO La Rosa",
        "La Rosa",
    ),
    "CSOA La Enredadera": mkReTag(
        r"CSOA La Enredadera"
    ),
    "Cinefórum": mkReTag(
        r"Cine f[óo]rum",
        r"Video F[oó]rum",
        r"Cine Latino",
        r"Cine club",
        r"pel[ií]cula",
    ),
    "Huelga": mkReTag(
        r"Huelga 11 N",
        r"Huelga general",
        r"Huelga Indefinida",
        r"a la huelga",
    ),
    "Taller": mkReTag(
        r"taller(es)?",
        r"taller intensivo",
        r"taller cocina vegana",
        r"Taller de cuerdas",
        r"Taller Web",
        r"Ciclo taller",
    ),
    "CS La Brecha": mkReTag(
        "CS La Brecha",
        "La Brecha"
    ),
    "Swing": mkReTag(
        r"Swing De Barrio",
        r"swing madrid",
    ),
    "Rebelión o Extinción": mkReTag(
        r"Rebeli[oó]n o Extinci[oó]n",
        r"Rebeli[oó]n Extinci[oó]n",
        r"Extinci[oó]n o Rebeli[oó]n",
        r"Extincti[óo]n Rebelli[óo]n"
    ),
    "La Farma": mkReTag(
        r"Arranca La Farma",
        r"La Farma",
    ),
    "Presentación libro": mkReTag(
        r"Presentaci[oó]n( de)? Libro",
    ),
    "Intercambio de libros": mkReTag(
        r"Intercambio Libros",
        r"Intercambio de Libros"
    ),
    "Club de lectura": mkReTag(
        r"(Club|Grupo) de lectura",
        r"Tertulia literaria",
    ),
    "Es la EKO": mkReTag(
        r"ES LA EKO",
        r"EKO",
        r"eko carabanchel"
    ),
    "Comida vegana": mkReTag(
        r"comida vegana",
        r"taller cocina vegana",
    ),
    "Micro abierto": mkReTag(
        r"Mi[kc]ro Abierto",
        r"Showcase y micro abierto"
    ),
    "Showcase": mkReTag(
        r"Showcase y micro abierto"
    ),
    "Local anarquista Magdalena": mkReTag(
        r"Local Anarquista Magdalena"
        r"magdalena",
    ),
    "CSOA la casika": mkReTag(
        r"CSOA La Casika",
        r"La Casika"
    ),
    "Acción directa no violenta": mkReTag(
        r"FIRMACI[Óo]N en Acción Directa No Violenta",
        r"Formaci[óo]n en ADNV",
        r"ADNV",
        r"acción directa no violenta",
        r"acción directa"
    ),
    "No monogamia": mkReTag(
        r"No monogamia",
        r"Poliamor( Madrid)?",
        r"Anarqu[íi]a Relacional:?",
    ),
    "Ateneo la Maliciosa": mkReTag(
        r"Ateneo La Maliciosa",
        r"La Maliciosa"
    ),
    "CSOA La Ferroviaria": mkReTag(
        r"La Ferroviaria",
        r"CSOA La Ferroviaria"
    ),
    "Sanidad pública": mkReTag(
        r"(Salud|Sanidad) P[úu]blica",
        r"Salvemos La Sanidad P[úU]blica Madrid",
        r"Yo Defiendo Sanidad P[úU]blica",
        r"MuEvete Por La Sanidad P[úU]blica 26 MAR",
        r"MEDSAP",
        r"Marea Blanca"
    ),
    "Educación pública": mkReTag(
        r"SALVEMOS LA EDUCACI[óO]N P[úU]BLICA",
        r"Plataforma De Vallekas Por La Educaci[oó]n P[uú]blica",
        r"menos lectivas",
    ),
    "Costura": mkReTag(
        "Antifashion",
        "coser",
        "costura"
    ),
    "Cartelería": mkReTag(
        "Carteler[ií]a",
        "Cartel"
    ),
    "Antiespecismo": mkReTag(
        r"Antiespecista",
        r"Vivotecnia",
        r"Cerremos Vivotecnia Por Los Animales",
        r"Cerremos Vivotecnia",
        r"Stop Animal Testing",
        r"Anti especismo",
        r"Liberaci[oó]n Animal",
        r"derechos animales",
        r"Experimentaci[oó]n Animal",
        r"Stop Animal Testing",
        r"Animales en Laboratorio"
    ),
    "Antirracismo": mkReTag(
        r"Madrid Antirracista",
        r"Antir r?acismo",
        r"descolonic[ée]monos",
        r"Asamblea descolonic[eé]monos",
        r"Racismo Estructural",
        r"SOS Racismo",
        r"Racismo Institucional",
        r"Asociaci[oó]n Ex Menas",
        r"Otoño Anti r?racista",
        r"Anti CIEs?"
    ),
    "Antirrepresivo": mkReTag(
        "Anti r?represivo",
        "Movimiento Anti r?represivo De Madrid"
    ),
    "Yoga": mkReTag(
        "Yoga",
        "YogaPatio Yoga Auto-Cuidado"
    ),
    "Deporte": mkReTag(
        r"Preparaci[oó]n F[ií]sica",
        r"Entrenamiento"
    ),
    "Antigordofobia": mkReTag(
        r"(anti )?Gordofobia",
        r"Bloke Grode",
        r"Bloke Gorde"
    ),
    "Crisis climática": mkReTag(
        r"Crisis? Clim[áa]tica",
        r"calentamiento global",
        r"Alianza por el Clima",
        r"cambio clim[aá]tico",
        r"Justicia Clim[aá]tica",
        r"Refugiados Clim[aá]ticos",
        r"Refugios clim[aá]ticos",
        r"Lucha Clim[aá]tica",
        r"activismo clim[aá]tico",
        r"Arte por el Clima"
    ),
    "Fanzine": mkReTag(
        r"Presentación Fanzine",
        r"Fanzines?"
    ),
    "Mad Convócala": mkReTag(
        r"mad conv[óo]ca la"
        r"mad\.conv[óo]ca\.la"
    ),
    "Arte Contemporáneo": mkReTag(
        r"Arte Contempor.neo"
    ),
    "Conversatorio": mkReTag(
        "concersatorio",
    ),
    "Batalla naval": mkReTag(
        r"Batalla Naval VK",
        r"Cofrad[ií]a Marinera De Vallekas",
        r"Vallekas Puerto De Mar"
    ),
    "Palestina": mkReTag(
        "Gaza",
        "De Gaza al mundo",
        "palestina libre",
        "Marea Palestina",
        "Acampada x Palestina",
        "Asamblea Madrid con Palestina",
        "Vallekas Por Palestina",
        "Artistas por Palestina",
        "Defendemos Palestina",
        "poes[íi]a por palestina",
        "free palestine",
    ),
    "Poesía": mkReTag(
        "Poesía Revindicativa"
    ),
    "Infantil": mkReTag(
        r"Pekes Friendly",
        r"Peques",
        r"niñ[aexo@]s",
        r"Actividad Infantil",
        r"teatro infantil"
    ),
    "Teatro": mkReTag(
        r"teatro infantil"
    ),
    "Aniversario 15M": mkReTag(
        r"\d+ años 15 M"
    ),
    "Kafeta": mkReTag(
        r"[cK]afeta",
        r"[cK]afeta de tardeo",
    ),
    "Asociación vecinal": mkReTag(
        r"Asociaci[oó]n(es)? Vecinal(es)?",
        r"Asociaci[oó]n De Vecin@s Alto Del Arenal"
    ),
    "CSA La Piluka": mkReTag(
        r"CSA La Piluka"
    ),
    "CSA 3 peces 3": mkReTag(
        r"CSA (Tres|3) Peces( (Tres|3))?",
        r"(Tres|3) peces (Tres|3)"
    ),
    "CSA La Cheli": mkReTag(
        r"CSA? La Cheli"
    ),
    "LGTBIQA+": mkReTag(
        r"LGTB[QIA\+]*+",
        r"Docentes LGTB[QI\+]*",
        r"Memoria Feminista Interseccional LGTB[QIA\+]*",
        r"Docentes LGTB[QIA\+]*",
        r"Colectivo Bisexual Taberna Bi",
        r"derechos LG(BT|TB)[QIA\+]*"
    ),
    "Radio": mkReTag(
        r"Radio Libre",
        r"Radio Vallekas",
        r"Radio libre",
        r"Radio Comunitaria",
        r"radio enlace",
        r"radios libres",
        r"[aÁ]gora Sol Radio"
    ),
    "Feminismo": mkReTag(
        r"asamblea feminista agz",
        r"feminismos?",
        r"transfeminismo",
        r"ecofeminismo",
        r"Movimiento Feminista Madrid",
    ),
    "EVA": mkReTag(
        r"EVA Sigue"
    ),
    "Repair café": mkReTag(
        r"Repair Caf[eé]( Madrid)?"
    ),
    "Sindicato de inquilinas": mkReTag(
        r"Sindicato De Inquilin[oax@]s"
    ),
    "Veganismo": mkReTag(
        r"Go Vegan",
        r"comida vegana",
        r"Vegano?",
        r"aprende veganismo",
        r"taller cocina vegana",
        r"taller vegano"
    ),
    "Derechos humanos": mkReTag(
        r"Derechos humanos",
        r"ddhh",
    ),
    "Espacio de Igualdad": mkReTag(
        r"Espacio de igualdad",
        r"Espacio de Igualdad Elena Arnedo Soriano",
    ),
    "Hacklab": mkReTag(
        r"Hacklab Uni(versidad)? Popular",
        r"hack lab",
        r"AdHack"
    ),
    "Mercadillo": mkReTag(
        r"Mercadillo",
        r"Mercadillo artesanas",
        r"Mercadillo Solidario"
    ),
    "Regularización": mkReTag(
        r"Regularizaci[oó]n( extraordinaria)?",
        r"Regularizaci[oó]n Ya",
        r"ILP Regularizaci[óo]n",
    ),
    "Servicios públicos": mkReTag(
        r"Servicios p[uú]blicos",
        r"Vallekas Por Lo P[uú]blico"
    ),
    "Aborto": mkReTag(
        r"aborto( libre)?",
        r"Derecho al Aborto"
    ),
    "8M": mkReTag(
        r"8M(\d+)?",
        r"Comisión 8M",
    ),
    "Antimilitarista": mkReTag(
        r"anti militarista",
        r"Alto El Fuego YA",
        r"Desarma Madrid",
        r"Stop Re Arm Europe"
    ),
    "Orgullo loco": mkReTag(
        r"Orgullo loco( Madrid)?",
        r"Orgullo loco prende madrid",
    ),
    "Vivienda": mkReTag(
        r"Vivienda es derecho",
        r"Organizaci[oó]n de Vivienda Tetuán",
        r"Sindicato Vivienda Carabanchel",
        r"Sindicato de Vivienda de Tetu[aá]n",
        r"Asamblea de Vivienda del Pilar",
        r"asamblea de vivienda de villalba",
        r"derecho a la vivienda",
        r"Lucha Inquilina",
        r"AVdP",
        r"Alquiler",
    ),
    "Solidaridad": mkReTag(
        r"Solidaridad",
        r"Solidaria",
        r"Actividad Solidaria"
    ),
    "Ley trans": mkReTag(
        "Ley trans",
        "Habra Ley Trans"
    ),
    "Pensiones": mkReTag(
        "Pensionistas",
        "Pensiones"
    ),
    "Migración": mkReTag(
        r"Migraci[óo]n(es)?",
        r"Resistencia Migrante",
        r"Cultura Migrante",
        r"La Ollita Migra",
        r"Ollita Migra",
        r"Ollita migrante"
    ),
    "Música": mkReTag(
        r"M[úu]sica( Social)?",
        r"Conciertos?",
    ),
    "Baile": mkReTag(
        r"Baile( Social)?"
    ),
    "Danza": mkReTag(
        r"Danza",
        r"Danza Contempor[aá]nea",
        r"Danzas Tradicionales"
    ),
    "IA": mkReTag(
        "inteligencia artificial"
    ),
    "Mesa redonda": mkReTag(
        r"Mesas? redondas?",
        r"Jornada y mesas? redondas?"
    ),
    "Ecología": mkReTag(
        r"Ecolog[iìí]a( social)?"
    ),
    "Justicia transformadora": mkReTag(
        "Justicia transformativa",
        "Justicia Transformadora"
    ),
    "Economía": mkReTag(
        "Econom[ií]a( popular)?",
    )
}, **mkDataReTag(
    "GNU",
    "Auto defensa",
    "Auto gestion",
    "Orgullo vallekano",
    "Orgullo critico",
    "La uni en la calle",
    "Canarias tiene un limite",
    "Orgullo critico",
    "Masacre Melilla",
    "Marea blanca",
    "Ley mordaza",
    "Lenguaje inclusivo",
    "En el cafe",
    "Acompañamiento juicio",
    "Transición energética",
    "Eskuelita okupa",
    "Madrid no se vende",
    "Centros de datos",
    "Diaspora canaria en brega",
    "Apoyo acción",
    "Violencia machista",
    "Hacer sindicalismo no es delito",
    "Haciendo Barrio",
    "Madrid contra la Lider",
    "12 de octubre Nada que celebrar",
    "Amigos de la tierra",
    "Concentración",
    "Espacio seguro",
    "Ateneo libertario Carabanchel Latina",
    "Sol tiene inquilinas",
    "Ecologistas en acción",
    "Recogida solidaria",
    "Rojava Azadi",
    "Soberanía comunicativa",
    "Acampada Sol",
    "Cine de verano",
    "Espacio liberado",
    "La horizontal",
    "Yo defiendo este árbol",
    "Ateneo republicano de Vallekas",
    "Puerto de Vallekas",
    "Derechos humanos y de la Tierra",
    "Salud mental",
    "Ninguna persona es ilegal",
    "Soberanía digital",
    "Arte emergente",
    "Comida de traje",
    "Comida popular",
    "Soberanía tecnológica",
    "Memoria histórica",
    "Apoyo mutuo",
    "Escuela de las periferias",
    "Aprendizaje colectivo",
    "Templo Afro",
    "Ocio Libre",
    "No a la tala",
    "No recortes en Madrid en igualdad",
    "La Villana",
    "Asesoría abierta",
    "Madrid no se vende",
    "Energía comunitaria",
    "La Caba",
    "La Prospe",
    "Madrid verde habitable",
    "Memoria democrática",
    "Seguridad integral",
    "Aka fest",
    "Salvemos nuestros parques",
    "Solución para Charo",
    "Más centros sociales y más empatía",
    "CPK Bancarrota",
    "Casa de campo",
    "Fiesta del agua",
    "Mothers rebellion",
    "No Chat Control",
    "No más recortes",
    "Recupera el espacio público",
    "Trabajadoras sexuales",
    "Lavapiés al límite",
    "Metro sí pero no así",
    "Alquiler seguro",
    "La brujula",
    "Pasa calles",
    "Auto cuidados",
    "Fridays for future",
    "Anticapitalismo",
    "No mixto",
    "Serigrafia",
    "CSA",
    "Techno",
    "Aarteo a presxs",
    "Abrir brecha",
    "Mujer vida libertad",
    "Defensa personal",
    "La Parceria",
    "No sin primaria",
    "Olla común",
)})

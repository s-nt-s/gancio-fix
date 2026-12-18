from enum import Enum, auto
from core.util import mkRe, reSearch
from re import Pattern
from core.model import Event
from typing import Optional


class AttKind(Enum):
    FORMAT = auto()
    TOPIC = auto()
    PUBLIC = auto()
    OTHER = auto()


class Attribute:
    __registry: list["Attribute"] = []

    @classmethod
    def register(cls, *attrs: "Attribute"):
        for a in attrs:
            if any(c.name == a.name for c in Attribute.__registry):
                raise ValueError(f"Field '{a.name}' already exists")
            Attribute.__registry.append(a)

    @classmethod
    def get(cls, kind: AttKind):
        return tuple((i for i in cls.__registry if cls.kind == kind))

    def __init_subclass__(
        cls, *,
        kind: AttKind,
        name: str,
        regex: Pattern,
        regex_title: Optional[Pattern] = None,
        regex_tag: Optional[Pattern] = None,
        regex_title_or_tag: Optional[Pattern] = None,
        regex_description: Optional[Pattern] = None,
        **kwargs
    ):
        super().__init_subclass__(**kwargs)
        Attribute.register(cls(
            name=name,
            kind=kind,
            regex=regex,
            regex_title=regex_title,
            regex_tag=regex_tag,
            regex_title_or_tag=regex_title_or_tag,
            regex_description=regex_description,
        ))

    def __init__(
        self,
        *,
        name: str,
        kind: AttKind,
        regex: Pattern,
        regex_title: Optional[Pattern] = None,
        regex_tag: Optional[Pattern] = None,
        regex_title_or_tag: Optional[Pattern] = None,
        regex_description: Optional[Pattern] = None,
    ):
        self.__name = name
        self.__kind = kind
        self.__regex = regex
        self.__regex_title = regex_title
        self.__regex_title_or_tag = regex_title_or_tag
        self.__regex_tag = regex_tag
        self.__regex_description = regex_description

    @property
    def name(self) -> str:
        return self.__name

    @property
    def kind(self):
        return self.__kind

    def isForMe(
        self,
        e: Event
    ) -> bool:
        for r in (
            self.__regex_title,
            self.__regex_title_or_tag,
            self.__regex,
        ):
            if reSearch(
                r,
                e.title,
            ):
                return True
        for r in (
            self.__regex_tag,
            self.__regex_title_or_tag,
            self.__regex,
        ):
            if reSearch(
                r,
                *e.tags
            ):
                return True
        for r in (
            self.__regex_description,
            self.__regex,
        ):
            if reSearch(r, e.description):
                return True
        return False


Attribute.register(
    Attribute(
        name="Cine",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"cine[\s-]*f[óo]rum",
            r"pel[ií]cula",
            r"cine[\s-]*club",
            r"Video[\s-]*f[óo]rum"
            r"cinebollum",
            r"documental",
            r"Pelis y Pili",
            r"proyectamos el documental",
            r"Duraci[oó]n del documental",
            r"proyecci[oó]n de la pel[ií]cula",
            r"cine de animaci[oó]n",
        ),
        regex_title_or_tag=mkRe(
            r"cine",
            r"proyecci[oó]n",
        )
    ),
    Attribute(
        name="Taller",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"taller(es)?",
            r"clases? de",
            r"hack-?lab",
            r"teknokasa",
            r'a-k-m-e',
            r'kawin',
            r"intercambio de idiomas",
            r"laboratorio ciudadano",
            r"la uni en",
            r'Repair\s*Caf[eé](\s*Madrid)?',
            r"Curso presencial",
            r"no compres\b.*\bcose",
        ),
        regex_title=mkRe(
            r"formaci[oó]n de",
            r"iniciaci[óo]n al",
            r"curso de",
        ),
        regex_tag=mkRe(
            r"coser",
            r"costura",
            r"bordar",
            r"intensivo",
            r"descoser"
        )
    ),
    Attribute(
        name="Danza",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"Swing\s*Del?\s*Barrio",
            r"Baile\s*Social",
            r"Danza\s*Contempor[aá]nea",
        ),
        regex_title_or_tag=mkRe(
            r"danzas?",
            r"bailes?",
            r"Swing",
        )
    ),
    Attribute(
        name="Teatro",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"mi[ck]ro\s*abierto",
            r"comedia perform[aá]tica",
        ),
        regex_title_or_tag=mkRe(
            r"teatro",
            r"teatral",
            r"performances?",
            r"dramaturgia"
        )
    ),
    Attribute(
        name="Música",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"ANARKO-M[ÚU]SICA",
            r"Jazz (4|for) a cause",
            r"ZAMBOMBA FLAMENCA",
            r"m[uú]sica electr[óo]nica",
            r"JAMLLECAS"
        ),
        regex_title_or_tag=mkRe(
            r"cancionero",
            r"conciertos?",
            r"coros?",
            r"swing",
            r"m[úu]sica",
            r"m[úu]sicaSocial",
            r"m[úu]sicaendirecto",
            r"rap",
            r"hip[\-\s]*hop",
            r"jam",
            r"cato",
        )
    ),
    Attribute(
        name="Conferencia",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"Psicolog[ií]a en el Ateneo",
            r"Charla[\-\s]*debate",
            r"Discusi[oó]n cr[ií]tica sobre",
            r"Presentaci[oó]n Informe",
            r"Charla Informativa",
            r"Anarkademia",
            r"conoce tus derechos",
            r"Jornadas? por",
            r"Damos la charlita",
            r"Charla cr[ií]tica",
            r"charla sobre",
            r"vendr[aá]n a conversar sobre",
            r"conversaremos con",
            r"A lo largo de la charla",
            r"en este coloquio",
            r"Habr[aá] charla",
            r"mesa redonda",
        ),
        regex_title_or_tag=mkRe(
            r"charlas?",
            r"conversatorios?",
            r"coloquios?",
            r"Conferencias?",
            r"presentaci[óo]n(es)?",
        ),
    ),
    Attribute(
        name="Asamblea",
        kink=AttKind.FORMAT,
        regex_title_or_tag=mkRe(
            r"asambleas?",
            r"Plenarios?",
        )
    ),
    Attribute(
        name="Exposición",
        kink=AttKind.FORMAT,
        regex_title_or_tag=mkRe(
            r"exposici[óo]n",
            r"mini[\s\-]*expo",
        )
    ),
    Attribute(
        name="Manifestación",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"marcha Republicana",
            r"bicicritica",
        ),
        regex_title_or_tag=mkRe(
            r"Manifestaci[oó]n(es)?",
            r'concentraci[oó]n',
        )
    ),
    Attribute(
        name="Club de lectura",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"(club|grupo)\s*de\s*lectura",
            r"tertulia Literaria",
            r"grupo de lectura",
            r"bookelarre",
            r"Filosof[ií]a PEC",
            r"Lectura y discusi[oó]n p[uú]blica",
            r"grupo abierto de lectura",
            r"leer un texto y razonar",
        )
    ),
    Attribute(
        name="Fiesta",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"kafeta",
            r"GAME NIGHT",
            r"Juegos de mesa",
            r"Paella Republicana",
            r"Comida bailable",
            r"gymkhana",
            r"Torneo de videojuegos",
            r"VEN A JUGAR",
            r"Karaoke",
            r"DJ Set(s|lists?)?",
            r"pintxadas?",
            r"elektronikas?",
            r"fiest[oó]n",
            r"pinchada",
            r"Sarao",
            r"cañeo",
        ),
        regex_title_or_tag=mkRe(
            r"Verm[uú]",
            r"fiestas?",
        )
    ),
    Attribute(
        name="Deporte",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"yoga",
            r"pilates",
            r"baloncesto",
            r"deporte",
            r"gimnasia",
            r"Artes Marciales",
            r"Gimnasia",
            r"Preparaci[oó]n F[íi]sica",
            r"Tai[\-\s]*Chi[\-\s]*Zen",
        ),
        regex_tag=mkRe(
            r"entrenamiento"
        )
    ),
    Attribute(
        name="Bienvenida",
        kink=AttKind.FORMAT,
        regex_title_or_tag=mkRe(
            r"ven a desayunar",
            r"bienvenida",
        )
    ),

    Attribute(
        name="Infantil",
        kink=AttKind.PUBLIC,
        regex=mkRe(
            r"infantil(es)?",
            r"para niñ[aex@]s",
            r"ven con tus peques",
        ),
        regex_tag=mkRe(
            r"niñ[aoex@]s"
        )
    ),
    Attribute(
        name="No mixto",
        kink=AttKind.PUBLIC,
        regex=mkRe(
            r"flinta",
            r"No[\-\s]*mixto",
            r"Sesi[oó]n exclusiva para mujeres",
            r"Bookelarre",
        )
    ),

    Attribute(
        name="Ecologismo",
        kink=AttKind.TOPIC,
        regex=mkRe(
            r"ecologismos?",
            r"ecolog[íi]as?"
        )
    ),
    Attribute(
        name="Feminismo",
        kink=AttKind.TOPIC,
        regex=mkRe(
            r"(trans)?feminismos?"
        )
    ),
    Attribute(
        name="Palestina",
        kink=AttKind.TOPIC,
        regex=mkRe(
            r"Palestina",
            r"Gaza",
            r"🇵🇸"
        )
    ),
    Attribute(
        name="Vivienda",
        kink=AttKind.TOPIC,
        regex=mkRe(
            r"PAH",
            r"Sindicato\s*de\s*Inquilin[ao]s",
            r"Afectad[oa]s por la hipoteca",
            r"Vivienda\s*Es\s*Derecho"
        ),
        regex_tag=mkRe(
            r"vivienda",
        )
    ),
    Attribute(
        name="Educación",
        kink=AttKind.TOPIC,
        regex=mkRe(
            r"Educaci[oó]n\s*P[úu]blica"
        ),
        regex_tag=mkRe(
            r"Educaci[oó]n",
        )
    ),
    Attribute(
        name="Sanidad",
        kink=AttKind.TOPIC,
        regex=mkRe(
            r"Sanidad\s*P[úu]blica"
        ),
        regex_tag=mkRe(
            r"sanidad",
        )
    ),
    Attribute(
        name="Hacklab",
        kink=AttKind.TOPIC,
        regex=mkRe(
            r"Hack[\-]*lab"
        )
    ),
    Attribute(
        name="Poesía",
        kink=AttKind.TOPIC,
        regex_title_or_tag=mkRe(
            r"poes[íi]a"
        )
    ),
    Attribute(
        name="Literatura",
        kink=AttKind.TOPIC,
        regex=mkRe(
            r"El libro analiza",
            r"Presentaci[oó]n\s*Libro",
            r"Presentaci[óo]n del? libro",
            r"Hablaremos con\b.*?\bsobre su libro",
            r"presenta(r[eé])?mos el (nuevo )?libro",
        ),
        regex_title_or_tag=mkRe(
            r"libros?"
        )
    ),
    Attribute(
        name="Literatura",
        kink=AttKind.TOPIC,
        regex=mkRe(
            r"Software Libre",
            r"linux",
            r"GNU",
            r"open[-\s]*source",
            r"c[óo]digo abierto"
        ),
    ),
    Attribute(
        name="Comida vegana",
        kink=AttKind.TOPIC,
        regex=mkRe(
            r"(comida|cena)\s*vegana",
            r"(comida|cena) 100% vegana",
        ),
    ),
    Attribute(
        name="Antiespecismo",
        kink=AttKind.TOPIC,
        regex=mkRe(
            r"veganismo",
            r"antie[\-\s]*specismo",
            r"liberaci[oó]n\s*animal",
        ),
    ),
)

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


class NoMixto(
    Attribute,
    name="No mixto",
    kink=AttKind.PUBLIC,
    regex=mkRe(
        "flinta",
        r"No[\-\s]*mixto",
        r"Sesi[oó]n exclusiva para mujeres",
    ),
):
    def isForMe(
        self,
        e: Event
    ) -> bool:
        if super().isForMe(e):
            return True
        if reSearch(
            "Bookelarre",
            e.title,
            *e.tags
        ) and reSearch(
            "ateneo\b.*\bmaliciosa",
            e.place.name if e.place else None
        ):
            return True
        return False


Attribute.register(
    Attribute(
        name="Cine",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"cine",
            r"cine[\s-]*for[úu]m",
            r"pel[ií]cula",
            r"cinebollum",
            r"documental",
            r"Pelis y Pili",
            r"proyectamos el documental",
            r"Duraci[oó]n del documental",
            r"proyecci[oó]n de la pel[ií]cula",
            r"cine de animaci[oó]n",
        )
    ),
    Attribute(
        name="Taller",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"taller(es)?",
            r"clases? de",
            r"intercambio de idiomas",
            r"hack-?lab",
            r"laboratorio ciudadano",
            r"la uni en",
            r"teknokasa",
            r'a-k-m-e',
            r'kawin',
            r'Repair\s*Caf[eé]',
            r"Curso presencial",
        ),
        regex_title=mkRe(
            r"formaci[oó]n de",
            r"curso de",
            r"no compres\b.*\bcose",
            r"iniciaci[óo]n al",
        ),
    ),
    Attribute(
        name="Danza",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"danzas?",
            r"bailes?",
        )
    ),
    Attribute(
        name="Teatro",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"teatro",
            r"teatral",
            r"mi[ck]ro abierto",
            r"performances?",
            r"comedia perform[aá]tica",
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
            r"m[uú]sica electr[óo]nica"
        ),
        regex_title=mkRe(
            r"cancionero",
            r"conciertos?",
            r"coros?",
            r"swing",
            r"m[úu]sica"
        )
    ),
    Attribute(
        name="Conferencia",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"Psicolog[ií]a en el Ateneo",
            r"Charla-debate",
            r"Discusi[oó]n cr[ií]tica sobre",
            r"Presentaci[oó]n Informe",
            r"Charla Informativa",
            r"Anarkademia",
            r"conoce tus derechos",
            r"Jornadas? por",
            r"Damos la charlita",
            "Charla cr[ií]tica",
            "charla sobre",
            "vendr[aá]n a conversar sobre",
            "conferencia",
            "conversaremos con",
            r"A lo largo de la charla",
            r"en este coloquio",
            r"Habr[aá] charla",
        ),
        regex_title_or_tag=mkRe(
            r"charla",
            r"presentaci[óo]n",
            r"libros?",
            r"Fanzines?",
            r"charlas?",
            r"conversatorios?",
            r"coloquios?",
            r"Conferencias?",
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
        regex=mkRe(
            r"exposici[óo]n",
            r"mini[\s\-]*expo",
        )
    ),
    Attribute(
        name="Manifestación",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"Manifestaci[oó]n(es)?",
            r"marcha Republicana",
            r'concentraci[oó]n',
            r"bicicritica",
        )
    ),
    Attribute(
        name="Club de lectura",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"club de lectura",
            r"tertulia Literaria",
            r"grupo de lectura",
            r"clubdelectura",
            r"grupodelectura",
            r"bookelarre",
            r"Filosof[ií]a PEC",
            r"Lectura y discusi[oó]n p[uú]blica",
            r"grupo abierto de lectura",
            r"leer un texto y razonar",
            r"El libro analiza",
            r"Presentaci[óo]n del? libro",
            r"Hablaremos con\b.*?\bsobre su libro",
            r"presenta(r[eé])?mos el (nuevo )?libro",
        )
    ),
    Attribute(
        name="Fiesta",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"kafeta",
            r"GAME NIGHT",
            r"Juegos de mesa",
            r"fiest[oó]n",
            r"pinchada",
            r"Sarao",
            r"fiesta",
            r"cañeo",
            r"Paella Republicana",
            r"Comida bailable",
            r"gymkhana",
            r"Torneo de videojuegos",
            r"VEN A JUGAR",
            r"Karaoke",
            r"DJ Set(s|lists?)?",
            r"pintxadas?",
            r"elektronikas?",
        ),
        regex_title_or_tag=mkRe(
            r"Verm[uú]",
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
        )
    ),

    Attribute(
        name="Infantil",
        kink=AttKind.PUBLIC,
        regex=mkRe(
            r"infantil(es)?",
            r"para niñ[aex@]s",
            r"ven con tus peques",
        )
    ),

    Attribute(
        name="Ecologismo",
        kink=AttKind.TOPIC,
        regex=mkRe(
            r"ecologismos?",
            r"ecolog[íi]as?"
        )
    )
)


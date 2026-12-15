from enum import Enum, auto
from core.util import mkRe
from re import Pattern
from core.model import Event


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
        **kwargs
    ):
        super().__init_subclass__(**kwargs)
        Attribute.register(cls(
            name=name,
            kind=kind,
            regex=regex,
        ))

    def __init__(
        self,
        *,
        name: str,
        kind: AttKind,
        regex: Pattern,
    ):
        self.__name = name
        self.__kind = kind
        self.__regex = regex

    @property
    def name(self) -> str:
        return self.__name

    @property
    def kind(self):
        return self.__kind

    @property
    def regex(self):
        return self.__regex

    def isForMe(
        self,
        e: Event
    ) -> bool:
        if self.__regex.search(e.title):
            return True
        for t in e.tags:
            if self.__regex.search(t):
                return True
        if e.description and self.__regex.search(e):
            return True
        return False


Attribute.register(
    Attribute(
        name="cine",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"cine",
            r"cine[\s-]*for[úu]m",
            r"pel[ií]cula",
        )
    ),
    Attribute(
        name="taller",
        kink=AttKind.FORMAT,
        regex=mkRe(
            r"taller(es)?",
        )
    )
)

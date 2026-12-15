import re
from typing import Callable, TypeVar, cast

T = TypeVar("T", bound=tuple)

re_sp = re.compile(r"\s+")


def build(x: type[T], obj: dict[str, object]) -> T:
    fields: tuple[str, ...] = getattr(x, "_fields")
    data = {field: obj.get(field) for field in fields}
    constructor = cast(Callable[..., T], x)
    return constructor(**data)


def mkRe(*args: str):
    arr = []
    for x in args:
        r"\s+".join(x.split())
        arr.append(x)
    r = r"\b(" + r"|".join(arr) + r")\b"
    return re.compile(r, flags=re.I)


def simplify(s: str):
    if s is None:
        return ''
    s = re_sp.sub(" ", s).strip()
    s = s.lower()
    for k, v in {
        "á": "a",
        "é": "e",
        "í": "i",
        "ó": "o",
        "ú": "u"
    }.items():
        s = s.replace(k, v)
    return s

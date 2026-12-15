from typing import NamedTuple, Optional
from core.util import simplify, build
import re


class Place(NamedTuple):
    id: int
    name: str
    address: str
    latitude: float
    longitude: float


class Event(NamedTuple):
    id: int
    title: str
    slug: str
    start_datetime: int
    end_datetime: int
    online_locations: str
    tags: tuple[str, ...]
    place: Place
    isRecurrent: Optional[bool] = None
    description: Optional[str] = None
    multidate: Optional[bool] = None
    parentId: Optional[int] = None

    @classmethod
    def build(cls, obj: dict):
        for k, tp in {
            'place': Place
        }.items():
            v = obj.get(k)
            if v:
                obj[k] = build(tp, v)
        obj['tags'] = tuple(obj.get('tags', []))
        rec = obj.get("recurrent", False)
        if isinstance(rec, dict) and rec:
            obj['isRecurrent'] = True
        elif rec is None:
            obj['isRecurrent'] = True
        return build(cls, obj)

    def get_plain_tags(self):
        tags: list[str] = []
        for t in self.tags:
            for x in re.split(r"\s+#\s*", t):
                x = simplify(x.lstrip("#"))
                if x and x not in tags:
                    tags.append(x)
        return tuple(tags)

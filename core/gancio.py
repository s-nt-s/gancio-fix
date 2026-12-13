from core.R import R
from datetime import datetime
from typing import Callable, NamedTuple, TypeVar, cast, Optional
from urllib.error import HTTPError


T = TypeVar("T", bound=tuple)


def build(x: type[T], obj: dict[str, object]) -> T:
    fields: tuple[str, ...] = getattr(x, "_fields")
    data = {field: obj.get(field) for field in fields}
    constructor = cast(Callable[..., T], x)
    return constructor(**data)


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

    @classmethod
    def build(cls, obj: dict):
        for k, tp in {
            'place': Place
        }.items():
            v = obj.get(k)
            if v:
                obj[k] = build(tp, v)
        obj['tags'] = tuple(obj.get('tags', []))
        return build(cls, obj)


def to_timestamp(d: datetime | int | None):
    if isinstance(d, int):
        d = datetime(d, 1, 1)
    if isinstance(d, datetime):
        return int(d.timestamp())


class Gancio:
    def __init__(
        self,
        host: str,
        user: str,
        password: str,
        start: Optional[datetime | int] = None,
        show_recurrent: Optional[bool] = None,
        max_items: Optional[int] = None
    ):
        token = self.__login(host, user, password)
        self.__r = R(
            root=f"{host}/api",
            headers={
                "Authorization": "Bearer " + token
            }
        )
        self.__start = to_timestamp(start)
        self.__show_recurrent = show_recurrent
        self.__max_items = max_items

    def __login(self, host: str, user: str, password: str):
        r = R.requests(
            "POST",
            f"{host}/oauth/login",
            data=dict(
                username=user,
                password=password,
                grant_type="password",
                client_id="self"
            )
        )
        if not isinstance(r, dict):
            raise ValueError()
        access_token = r.get("access_token")
        if not isinstance(access_token, str):
            raise ValueError()
        return access_token

    def user(self):
        data = self.__r.get("/user")
        if not isinstance(data, dict):
            raise ValueError()
        return data

    def events(self):
        data = {k: v for k, v in dict(
            show_recurrent=self.__show_recurrent,
            max=self.__max_items,
            start=self.__start
        ).items() if v is not None}
        events = self.__r.get("/events", data=data)
        if not isinstance(events, list):
            raise ValueError()
        data: list[Event] = []
        for e in events:
            if not isinstance(e, dict):
                raise ValueError()
            data.append(Event.build(e))
        return tuple(data)

    def tags(self):
        tags: dict[str, int] = {}
        for e in self.events():
            for t in e.tags:
                tags[t] = tags.get(t, 0) + 1
        tags = dict(sorted(tags.items(), key=lambda kv: (kv[1], kv[0])))
        return tags

    def places(self):
        places: dict[Place, int] = {}
        for e in self.events():
            if e.place:
                places[e.place] = places.get(e.place, 0) + 1
        places = dict(sorted(places.items(), key=lambda kv: (kv[1], kv[0])))
        return places

    def edit(self, id: int, **data):
        if not data:
            return
        data = {**{"id": id}, **data}
        return self.__r.put("/event", data=data)


if __name__ == "__main__":
    from os import environ
    g = Gancio(
        environ['GANCIO_HOST'],
        environ['GANCIO_USER'],
        environ['GANCIO_PASS'],
        start=2000,
        show_recurrent=True
    )
    r = g.edit(1, title="borrame editadoooo", place_id=1)
    #print(json.dumps(r, indent=2))
    print(r)
    

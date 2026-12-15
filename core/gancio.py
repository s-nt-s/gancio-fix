from core.R import R
from datetime import datetime
from typing import Optional
from urllib.error import HTTPError
from urllib.parse import quote
from core.model import Event, Place
import logging

logger = logging.getLogger(__name__)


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
        max_items: Optional[int] = None,
        show_recurrent: Optional[bool] = False,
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
            dict,
            "POST",
            f"{host}/oauth/login",
            data=dict(
                username=user,
                password=password,
                grant_type="password",
                client_id="self"
            )
        )
        access_token = r.get("access_token")
        if not isinstance(access_token, str):
            raise ValueError()
        return access_token

    def user(self):
        return self.__r.get(dict, "/user")

    def event(self, id: int):
        try:
            r = self.__r.get(
                dict,
                f'/event/detail/{id}',
            )
            return Event.build(r)
        except HTTPError as e:
            if e.code != 404:
                raise
            logger.warning(f"Event[id={id}] not found")

    def events(self):
        data = {k: v for k, v in dict(
            show_recurrent=self.__show_recurrent,
            max=self.__max_items,
            start=self.__start
        ).items() if v is not None}
        events = self.__r.get(
            list,
            "/events",
            data=data
        )
        data: list[Event] = []
        for e in events:
            if not isinstance(e, dict):
                raise ValueError()
            ev = Event.build(e)
            if self.__show_recurrent is False and ev.isRecurrent is None:
                ev = ev._replace(isRecurrent=False)
            data.append(ev)
        return tuple(data)

    def tags(self):
        tags: dict[str, int] = {}
        try:
            for t in self.__r.get(list, '/tags'):
                tags[t['tag']] = t['count']
        except HTTPError as e:
            if e.code != 403:
                raise
            for e in self.events():
                for t in e.tags:
                    tags[t] = tags.get(t, 0) + 1
        tags = dict(sorted(
            tags.items(),
            key=lambda kv: (-kv[1], kv[0])
        ))
        return tags

    def delete_tag(self, tag: str):
        try:
            r = self.__r.delete(str, f"/tag/{quote(tag, safe='')}")
            if r != "OK":
                raise ValueError(r)
        except HTTPError as e:
            if e.code != 404:
                raise
            logger.warning(f"tag[{tag}] not found")

    def places(self):
        places: dict[Place, int] = {}
        for e in self.events():
            if e.place:
                places[e.place] = places.get(e.place, 0) + 1
        places = dict(sorted(
            places.items(),
            key=lambda kv: (-kv[1], kv[0])
        ))
        return places

    def edit(
        self,
        id: int,
        **data
    ):
        if "id" in data:
            raise ValueError(data)
        if not data:
            return None
        old_val = self.event(id)
        if old_val is None:
            return None
        if old_val.parentId is not None or old_val.isRecurrent is True:
            raise NotImplementedError("Recurrent event")
        new_val = {**{"id": id}, **data}
        for k, v in {
            "tags": old_val.tags,
            "start_datetime": old_val.start_datetime,
            "end_datetime": old_val.end_datetime,
            "online_locations": old_val.online_locations,
            "description": old_val.description,
            "multidate": old_val.multidate,
            "place_id": old_val.place.id if old_val.place else None,
            "image": "keep"
        }.items():
            if v is not None and k not in new_val:
                new_val[k] = v
        return self.__r.put(dict, "/event", data=new_val)

    def fix(
        self,
        id: int,
        place_id: Optional[int] = None,
        tags: Optional[tuple[str, ...]] = None
    ):
        return self.edit(
            id,
            place_id=place_id,
            tags=tags,
        )


if __name__ == "__main__":
    from os import environ
    g = Gancio(
        environ['GANCIO_HOST'],
        environ['GANCIO_USER'],
        environ['GANCIO_PASS'],
        start=2000,
        show_recurrent=False
    )
    r = g.tags()
    for k, v in r.items():
        print(v, k)


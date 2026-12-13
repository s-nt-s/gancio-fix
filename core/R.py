import json
from urllib.parse import urlencode, urlsplit, urlunsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from typing import Optional


def decode(content: bytes, encoding: str):
    if not content:
        return None
    text = content.decode(encoding or "utf-8")
    text = text.strip()
    if len(text) == 0:
        return None
    return text


class R:
    def __init__(self, root: str, headers: Optional[dict] = None):
        self.__root = root
        self.__headers = headers

    def put(self, path: str, data: Optional[dict] = None):
        return R.requests(
            "PUT",
            f"{self.__root}{path}",
            data=data,
            headers=self.__headers
        )

    def post(self, path: str, data: Optional[dict] = None):
        return R.requests(
            "POST",
            f"{self.__root}{path}",
            data=data,
            headers=self.__headers
        )

    def get(self, path: str, data: Optional[dict] = None):
        return R.requests(
            "GET",
            f"{self.__root}{path}",
            data=data,
            headers=self.__headers
        )

    @classmethod
    def requests(cls, method: str, url: str, data: Optional[dict] = None, headers: Optional[dict] = None):
        method = method.upper()
        headers = headers or {}
        headers.update({
            "Accept": "application/json"
        })

        body = None
        if method == "GET" and data:
            parts = urlsplit(url)
            query = urlencode(data, doseq=True)
            url = urlunsplit(
                (parts.scheme, parts.netloc, parts.path,
                 f"{parts.query}&{query}" if parts.query else query, parts.fragment)
            )
        elif method == "POST" and data:
            body = urlencode(data, doseq=True).encode("utf-8")
            headers["Content-Type"] = "application/x-www-form-urlencoded"
        elif data:
            body = json.dumps(data).encode("utf-8")
            headers["Content-Type"] = "application/json"

        request = Request(
            url,
            data=body,
            headers=headers,
            method=method
        )
        content = cls.__get_content(request)
        if not content:
            return None
        return json.loads(content)

    @classmethod
    def __get_content(cls, request: Request):
        try:
            with urlopen(request) as r:
                return decode(
                    r.read(),
                    r.headers.get_content_charset() 
                )
        except HTTPError as e:
            text = decode(
                e.read(),
                e.headers.get_content_charset()
            )
            e.msg = f"{e.msg} {request.full_url} {text}"
            raise

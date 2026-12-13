import json
from collections.abc import Awaitable, Callable


class Response:
    def __init__(
        self,
        body: str | None = None,
        status: int = 200,
        headers: dict[str, str] | None = None,
    ) -> None:
        self.status = status
        self.body = body

        if headers:
            if not headers.get("Content-Type"):
                headers["Content-Type"] = "test/plain"
        else:
            headers = {"Content-Type": "text/plain"}

        self.headers: dict[str, str] = {} if not headers else headers

    async def __call__(self, send: Callable[[dict], Awaitable[None]]):
        await send(
            {
                "type": "http.response.start",
                "status": self.status,
                "headers": [[k.encode(), v.encode()] for k, v in self.headers.items()],
            }
        )
        await send(
            {
                "type": "http.response.body",
                "body": b"" if not self.body else self.body.encode("utf-8"),
            }
        )


class JSONResponse(Response):
    def __init__(
        self, body: dict, status: int = 200, headers: dict[str, str] | None = None
    ) -> None:
        body_str = json.dumps(body, ensure_ascii=True)
        if headers:
            if not headers.get("Content-Type"):
                headers["Content-Type"] = "application/json"
        else:
            headers = {"Content-Type": "application/json"}
        super().__init__(body=body_str, status=status, headers=headers)

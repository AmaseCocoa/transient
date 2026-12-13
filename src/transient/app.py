import inspect

from asgiref.typing import Scope

from transient.response import Response
from transient.router import Router


class Transient(Router):
    async def __call__(self, scope: Scope, receive, send):
        assert scope["type"] == "http"

        result = self._router.find(scope["path"], scope["method"])

        if result:
            f = result["func"]
            if inspect.iscoroutinefunction(f):
                r = await f()
            else:
                r = f()

            match r:
                case str():
                    r = Response(r)
                    await r(send)
                case Response():
                    await r(send)
                case _:
                    raise TypeError('Invalid Response')
        else:
            r = Response('Not Found', 404)
            await r(send)

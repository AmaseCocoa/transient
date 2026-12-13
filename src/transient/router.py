from collections.abc import Callable
from functools import wraps
from typing import TypedDict


class RouterResult(TypedDict):
    func: Callable
    params: dict[str, str]


class TrieNode:
    def __init__(self):
        self.children: dict[str, TrieNode] = {}
        self.param_child = {}
        self.end = False
        self.funcs: dict[str, Callable] = {}


class RouterTrie:
    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, path: str, func: Callable, method: str):
        node = self.root
        path_split = path.split("/")
        for p in path_split:
            if p not in node.children:
                node.children[p] = TrieNode()

            node = node.children[p]

        METHOD = method.upper()
        node.funcs[METHOD] = func
        node.end = True

    def find(self, path: str, method: str) -> RouterResult | None:
        node = self.root
        for ch in path.split("/"):
            if ch not in node.children:
                return None
            node = node.children[ch]

        if node.end:
            route = node.funcs.get(method.upper())
            if route:
                return {"func": route, "params": {}}

        return None


class Router:
    def __init__(self) -> None:
        self._router = RouterTrie()

    def route(self, path, method: str):
        def decorator(func):
            self._router.insert(path, func, method)

            @wraps(func)
            def wrapper(*args, **kwargs):
                return func(*args, **kwargs)

            return wrapper

        return decorator

    def get(self, path):
        return self.route(path, "get")

    def post(self, path):
        return self.route(path, "post")


router = Router()


@router.post("/test")
def test():
    pass


print(router._router.find("/test", "get"))

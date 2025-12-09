from typing import TypeVar

V = TypeVar("V")


class CaseInsensitiveDict[V](dict[str, V]):
    def __setitem__(self, key: str, value: V) -> None:
        super().__setitem__(key.lower(), value)

    def __getitem__(self, key: str) -> V:
        return super().__getitem__(key.lower())

    def __contains__(self, key: object) -> bool:
        if not isinstance(key, str):
            return False
        return super().__contains__(key.lower())

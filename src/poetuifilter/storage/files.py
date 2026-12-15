from collections.abc import Callable
from pathlib import Path
from typing import TYPE_CHECKING, Any

from poetuifilter.storage import loader, writer

if TYPE_CHECKING:
    from _typeshed import DataclassInstance


def read_yaml[T](dir: Path, file_name: str, parse: Callable[[Any], T]) -> T:
    return parse(loader.load((dir / file_name).read_text(encoding="utf-8")))


def write_yaml(data: DataclassInstance, dir: Path, file_name: str):
    (dir / file_name).write_text(writer.dump(data), encoding="utf-8")

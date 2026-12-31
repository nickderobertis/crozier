

from __future__ import annotations

import typing

if typing.TYPE_CHECKING:
    from .folders import Folders
FoldersParent = typing.Union[str, "Folders"]

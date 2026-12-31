

from __future__ import annotations

import typing

if typing.TYPE_CHECKING:
    from .collections import Collections
CollectionsGroup = typing.Union[str, "Collections"]

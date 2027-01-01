

from __future__ import annotations

import typing

if typing.TYPE_CHECKING:
    from .files import Files
UsersAvatar = typing.Union[str, "Files"]

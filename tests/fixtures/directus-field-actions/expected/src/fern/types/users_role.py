

from __future__ import annotations

import typing

if typing.TYPE_CHECKING:
    from .roles import Roles
UsersRole = typing.Union[str, "Roles"]

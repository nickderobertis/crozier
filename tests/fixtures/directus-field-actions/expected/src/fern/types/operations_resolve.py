

from __future__ import annotations

import typing

if typing.TYPE_CHECKING:
    from .operations import Operations
OperationsResolve = typing.Union[str, "Operations"]

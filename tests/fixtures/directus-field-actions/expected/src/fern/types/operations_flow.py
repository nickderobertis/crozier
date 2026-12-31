

from __future__ import annotations

import typing

if typing.TYPE_CHECKING:
    from .flows import Flows
OperationsFlow = typing.Union[str, "Flows"]

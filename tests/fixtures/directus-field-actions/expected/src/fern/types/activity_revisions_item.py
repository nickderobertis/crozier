

from __future__ import annotations

import typing

if typing.TYPE_CHECKING:
    from .revisions import Revisions
ActivityRevisionsItem = typing.Union[int, "Revisions"]

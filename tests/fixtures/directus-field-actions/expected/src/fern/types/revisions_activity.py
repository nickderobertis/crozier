

from __future__ import annotations

import typing

if typing.TYPE_CHECKING:
    from .activity import Activity
RevisionsActivity = typing.Union[int, "Activity"]

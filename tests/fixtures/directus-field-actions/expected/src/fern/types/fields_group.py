

from __future__ import annotations

import typing

if typing.TYPE_CHECKING:
    from .fields import Fields
FieldsGroup = typing.Union[int, "Fields"]

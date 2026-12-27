

from __future__ import annotations

import typing

from .base_attribute_dto_v2 import BaseAttributeDtoV2

if typing.TYPE_CHECKING:
    from .base_attribute_dto_v3 import BaseAttributeDtoV3
BaseAttributeDto = typing.Union[BaseAttributeDtoV2, "BaseAttributeDtoV3"]

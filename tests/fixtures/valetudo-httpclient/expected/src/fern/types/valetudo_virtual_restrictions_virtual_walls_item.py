

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .valetudo_virtual_restrictions_virtual_walls_item_points import ValetudoVirtualRestrictionsVirtualWallsItemPoints


class ValetudoVirtualRestrictionsVirtualWallsItem(UniversalBaseModel):
    points: typing.Optional[ValetudoVirtualRestrictionsVirtualWallsItemPoints] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

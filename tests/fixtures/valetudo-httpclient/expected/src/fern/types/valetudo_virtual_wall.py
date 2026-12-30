

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .valetudo_virtual_wall_points import ValetudoVirtualWallPoints


class ValetudoVirtualWall(UniversalBaseModel):
    points: typing.Optional[ValetudoVirtualWallPoints] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .valetudo_virtual_wall_points_pa import ValetudoVirtualWallPointsPa
from .valetudo_virtual_wall_points_pb import ValetudoVirtualWallPointsPb


class ValetudoVirtualWallPoints(UniversalBaseModel):
    p_a: typing_extensions.Annotated[
        typing.Optional[ValetudoVirtualWallPointsPa], FieldMetadata(alias="pA"), pydantic.Field(alias="pA")
    ] = None
    p_b: typing_extensions.Annotated[
        typing.Optional[ValetudoVirtualWallPointsPb], FieldMetadata(alias="pB"), pydantic.Field(alias="pB")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

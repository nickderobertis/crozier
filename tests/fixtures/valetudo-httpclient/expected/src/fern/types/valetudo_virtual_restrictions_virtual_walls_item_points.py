

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .valetudo_virtual_restrictions_virtual_walls_item_points_pa import (
    ValetudoVirtualRestrictionsVirtualWallsItemPointsPa,
)
from .valetudo_virtual_restrictions_virtual_walls_item_points_pb import (
    ValetudoVirtualRestrictionsVirtualWallsItemPointsPb,
)


class ValetudoVirtualRestrictionsVirtualWallsItemPoints(UniversalBaseModel):
    p_a: typing_extensions.Annotated[
        typing.Optional[ValetudoVirtualRestrictionsVirtualWallsItemPointsPa],
        FieldMetadata(alias="pA"),
        pydantic.Field(alias="pA"),
    ] = None
    p_b: typing_extensions.Annotated[
        typing.Optional[ValetudoVirtualRestrictionsVirtualWallsItemPointsPb],
        FieldMetadata(alias="pB"),
        pydantic.Field(alias="pB"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

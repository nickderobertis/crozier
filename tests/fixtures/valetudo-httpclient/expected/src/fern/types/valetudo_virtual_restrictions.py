

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .valetudo_virtual_restrictions_restricted_zones_item import ValetudoVirtualRestrictionsRestrictedZonesItem
from .valetudo_virtual_restrictions_virtual_walls_item import ValetudoVirtualRestrictionsVirtualWallsItem


class ValetudoVirtualRestrictions(UniversalBaseModel):
    virtual_walls: typing_extensions.Annotated[
        typing.Optional[typing.List[ValetudoVirtualRestrictionsVirtualWallsItem]],
        FieldMetadata(alias="virtualWalls"),
        pydantic.Field(alias="virtualWalls"),
    ] = None
    restricted_zones: typing_extensions.Annotated[
        typing.Optional[typing.List[ValetudoVirtualRestrictionsRestrictedZonesItem]],
        FieldMetadata(alias="restrictedZones"),
        pydantic.Field(alias="restrictedZones"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

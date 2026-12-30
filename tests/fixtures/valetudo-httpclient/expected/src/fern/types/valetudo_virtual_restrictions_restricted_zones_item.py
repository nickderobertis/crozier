

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .valetudo_virtual_restrictions_restricted_zones_item_points import (
    ValetudoVirtualRestrictionsRestrictedZonesItemPoints,
)
from .valetudo_virtual_restrictions_restricted_zones_item_type import ValetudoVirtualRestrictionsRestrictedZonesItemType


class ValetudoVirtualRestrictionsRestrictedZonesItem(UniversalBaseModel):
    type: typing.Optional[ValetudoVirtualRestrictionsRestrictedZonesItemType] = None
    points: typing.Optional[ValetudoVirtualRestrictionsRestrictedZonesItemPoints] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

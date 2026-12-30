

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .valetudo_restricted_zone_points import ValetudoRestrictedZonePoints
from .valetudo_restricted_zone_type import ValetudoRestrictedZoneType


class ValetudoRestrictedZone(UniversalBaseModel):
    type: typing.Optional[ValetudoRestrictedZoneType] = None
    points: typing.Optional[ValetudoRestrictedZonePoints] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

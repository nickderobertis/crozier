

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .valetudo_restricted_zone_points_pa import ValetudoRestrictedZonePointsPa
from .valetudo_restricted_zone_points_pb import ValetudoRestrictedZonePointsPb
from .valetudo_restricted_zone_points_pc import ValetudoRestrictedZonePointsPc
from .valetudo_restricted_zone_points_pd import ValetudoRestrictedZonePointsPd


class ValetudoRestrictedZonePoints(UniversalBaseModel):
    p_a: typing_extensions.Annotated[
        typing.Optional[ValetudoRestrictedZonePointsPa], FieldMetadata(alias="pA"), pydantic.Field(alias="pA")
    ] = None
    p_b: typing_extensions.Annotated[
        typing.Optional[ValetudoRestrictedZonePointsPb], FieldMetadata(alias="pB"), pydantic.Field(alias="pB")
    ] = None
    p_c: typing_extensions.Annotated[
        typing.Optional[ValetudoRestrictedZonePointsPc], FieldMetadata(alias="pC"), pydantic.Field(alias="pC")
    ] = None
    p_d: typing_extensions.Annotated[
        typing.Optional[ValetudoRestrictedZonePointsPd], FieldMetadata(alias="pD"), pydantic.Field(alias="pD")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

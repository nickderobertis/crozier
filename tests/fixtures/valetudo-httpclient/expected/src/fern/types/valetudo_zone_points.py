

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .valetudo_zone_points_pa import ValetudoZonePointsPa
from .valetudo_zone_points_pb import ValetudoZonePointsPb
from .valetudo_zone_points_pc import ValetudoZonePointsPc
from .valetudo_zone_points_pd import ValetudoZonePointsPd


class ValetudoZonePoints(UniversalBaseModel):
    p_a: typing_extensions.Annotated[
        typing.Optional[ValetudoZonePointsPa], FieldMetadata(alias="pA"), pydantic.Field(alias="pA")
    ] = None
    p_b: typing_extensions.Annotated[
        typing.Optional[ValetudoZonePointsPb], FieldMetadata(alias="pB"), pydantic.Field(alias="pB")
    ] = None
    p_c: typing_extensions.Annotated[
        typing.Optional[ValetudoZonePointsPc], FieldMetadata(alias="pC"), pydantic.Field(alias="pC")
    ] = None
    p_d: typing_extensions.Annotated[
        typing.Optional[ValetudoZonePointsPd], FieldMetadata(alias="pD"), pydantic.Field(alias="pD")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

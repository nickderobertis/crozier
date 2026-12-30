

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .valetudo_virtual_restrictions_restricted_zones_item_points_pa import (
    ValetudoVirtualRestrictionsRestrictedZonesItemPointsPa,
)
from .valetudo_virtual_restrictions_restricted_zones_item_points_pb import (
    ValetudoVirtualRestrictionsRestrictedZonesItemPointsPb,
)
from .valetudo_virtual_restrictions_restricted_zones_item_points_pc import (
    ValetudoVirtualRestrictionsRestrictedZonesItemPointsPc,
)
from .valetudo_virtual_restrictions_restricted_zones_item_points_pd import (
    ValetudoVirtualRestrictionsRestrictedZonesItemPointsPd,
)


class ValetudoVirtualRestrictionsRestrictedZonesItemPoints(UniversalBaseModel):
    p_a: typing_extensions.Annotated[
        typing.Optional[ValetudoVirtualRestrictionsRestrictedZonesItemPointsPa],
        FieldMetadata(alias="pA"),
        pydantic.Field(alias="pA"),
    ] = None
    p_b: typing_extensions.Annotated[
        typing.Optional[ValetudoVirtualRestrictionsRestrictedZonesItemPointsPb],
        FieldMetadata(alias="pB"),
        pydantic.Field(alias="pB"),
    ] = None
    p_c: typing_extensions.Annotated[
        typing.Optional[ValetudoVirtualRestrictionsRestrictedZonesItemPointsPc],
        FieldMetadata(alias="pC"),
        pydantic.Field(alias="pC"),
    ] = None
    p_d: typing_extensions.Annotated[
        typing.Optional[ValetudoVirtualRestrictionsRestrictedZonesItemPointsPd],
        FieldMetadata(alias="pD"),
        pydantic.Field(alias="pD"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

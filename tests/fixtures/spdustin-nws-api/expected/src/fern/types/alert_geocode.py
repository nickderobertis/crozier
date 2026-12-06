

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nws_zone_id import NwsZoneId


class AlertGeocode(UniversalBaseModel):
    """
    Lists of codes for NWS public zones and counties affected by the alert.
    """

    ugc: typing_extensions.Annotated[
        typing.Optional[typing.List[NwsZoneId]],
        FieldMetadata(alias="UGC"),
        pydantic.Field(alias="UGC", description="A list of NWS public zone or county identifiers."),
    ] = None
    """
    A list of NWS public zone or county identifiers.
    """

    same: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="SAME"),
        pydantic.Field(
            alias="SAME", description="A list of SAME (Specific Area Message Encoding) codes for affected counties."
        ),
    ] = None
    """
    A list of SAME (Specific Area Message Encoding) codes for affected counties.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

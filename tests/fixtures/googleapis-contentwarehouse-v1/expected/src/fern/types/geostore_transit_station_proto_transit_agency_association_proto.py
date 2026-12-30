

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto


class GeostoreTransitStationProtoTransitAgencyAssociationProto(UniversalBaseModel):
    """
    The association between this station and the agency which services this station.
    """

    agency: typing.Optional[GeostoreFeatureIdProto] = pydantic.Field(default=None)
    """
    The transit agency which services this station.
    """

    station_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stationCode"),
        pydantic.Field(
            alias="stationCode",
            description="A station code uniquely identifies a transit station within the transit agency's network.",
        ),
    ] = None
    """
    A station code uniquely identifies a transit station within the transit agency's network.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

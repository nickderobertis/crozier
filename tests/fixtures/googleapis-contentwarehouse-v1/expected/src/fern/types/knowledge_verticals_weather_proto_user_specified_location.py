

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .google_type_lat_lng import GoogleTypeLatLng


class KnowledgeVerticalsWeatherProtoUserSpecifiedLocation(UniversalBaseModel):
    """
    A user specified location to trigger weather for a specific location. Also it can be generalized for other verticals.
    """

    feature_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="featureId"),
        pydantic.Field(alias="featureId", description="(Mandatory) Oyster ID."),
    ] = None
    """
    (Mandatory) Oyster ID.
    """

    lat_lng: typing_extensions.Annotated[
        typing.Optional[GoogleTypeLatLng],
        FieldMetadata(alias="latLng"),
        pydantic.Field(
            alias="latLng", description="(Mandatory) Coordinates of the location for which weather is requested."
        ),
    ] = None
    """
    (Mandatory) Coordinates of the location for which weather is requested.
    """

    location_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="locationName"),
        pydantic.Field(
            alias="locationName",
            description='The name to display. If specified it will override the formatted address of "feature_id".',
        ),
    ] = None
    """
    The name to display. If specified it will override the formatted address of "feature_id".
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    MID corresponding to the location from feature_id.
    """

    timezone: typing.Optional[str] = pydantic.Field(default=None)
    """
    The timezone to display the current conditions observation time. Optional and will override the timezone of "feature_id".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

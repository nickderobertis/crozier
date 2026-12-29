

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .country_location_info_type import CountryLocationInfoType
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_point_proto import GeostorePointProto


class CountryLocationInfo(UniversalBaseModel):
    """
    This represents one location.
    """

    center: typing.Optional[GeostorePointProto] = pydantic.Field(default=None)
    """
    The latitude and longitude of the conceptual center of the location. For cities, this would be the center of the downtown, or maybe the location of city hall. For states and countries it might be the capital city. But there are no guarantees and this may be any random point inside the location.
    """

    city: typing.Optional[str] = None
    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human readable name hierarchy. Only the relevant fields will be present. For example for city GeoLocations, sub_locality field will not be present. Cleared during index creation.
    """

    county: typing.Optional[str] = None
    enclosing_state_feature_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="enclosingStateFeatureId"),
        pydantic.Field(
            alias="enclosingStateFeatureId",
            description="Oyster feature ID of the enclosing state. Cleared during index creation.",
        ),
    ] = None
    """
    Oyster feature ID of the enclosing state. Cleared during index creation.
    """

    feature_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="featureId"),
        pydantic.Field(
            alias="featureId", description="Oyster feature ID of the location. Cleared during index creation."
        ),
    ] = None
    """
    Oyster feature ID of the location. Cleared during index creation.
    """

    state: typing.Optional[str] = None
    state_id_fprint: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="stateIdFprint"),
        pydantic.Field(
            alias="stateIdFprint",
            description="32 bit fingerprint of the feature id of the state of this location. For cities and sub-localities it will be the enclosing state. For state locations, it will be fingerprint of the feture-id of the location itself. Populated during index creation.",
        ),
    ] = None
    """
    32 bit fingerprint of the feature id of the state of this location. For cities and sub-localities it will be the enclosing state. For state locations, it will be fingerprint of the feture-id of the location itself. Populated during index creation.
    """

    sub_locality: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="subLocality"), pydantic.Field(alias="subLocality")
    ] = None
    type: typing.Optional[CountryLocationInfoType] = pydantic.Field(default=None)
    """
    Type of the location (sub-locality, city, state etc).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

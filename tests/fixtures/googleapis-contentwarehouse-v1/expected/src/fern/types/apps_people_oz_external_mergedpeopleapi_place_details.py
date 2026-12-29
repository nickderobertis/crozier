

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_lat_lng import AppsPeopleOzExternalMergedpeopleapiLatLng
from .apps_people_oz_external_mergedpeopleapi_opening_hours import AppsPeopleOzExternalMergedpeopleapiOpeningHours
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)


class AppsPeopleOzExternalMergedpeopleapiPlaceDetails(UniversalBaseModel):
    """
    Metadata specific to places.
    """

    google_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="googleUrl"),
        pydantic.Field(
            alias="googleUrl",
            description="A URL hosted by Google providing more information about this place This is the URL returned by Places API in the Place.Url.google field",
        ),
    ] = None
    """
    A URL hosted by Google providing more information about this place This is the URL returned by Places API in the Place.Url.google field
    """

    lat_lng: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiLatLng],
        FieldMetadata(alias="latLng"),
        pydantic.Field(alias="latLng"),
    ] = None
    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    opening_hours: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiOpeningHours],
        FieldMetadata(alias="openingHours"),
        pydantic.Field(alias="openingHours"),
    ] = None
    primary_type_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="primaryTypeName"),
        pydantic.Field(
            alias="primaryTypeName",
            description='The name of the primary type. Examples of primary type are: "art_school", "clothing_wholesaler", etc. All primary types can be found at http://shortn/_veqh6UwWdc',
        ),
    ] = None
    """
    The name of the primary type. Examples of primary type are: "art_school", "clothing_wholesaler", etc. All primary types can be found at http://shortn/_veqh6UwWdc
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)
from .apps_people_oz_external_mergedpeopleapi_point_spec import AppsPeopleOzExternalMergedpeopleapiPointSpec


class AppsPeopleOzExternalMergedpeopleapiAddress(UniversalBaseModel):
    country: typing.Optional[str] = None
    country_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="countryCode"), pydantic.Field(alias="countryCode")
    ] = None
    encoded_place_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="encodedPlaceId"),
        pydantic.Field(
            alias="encodedPlaceId",
            description="FeatureId associated with the address. The format is the same as that used for ids in PLACE containers in SourceIdentity.",
        ),
    ] = None
    """
    FeatureId associated with the address. The format is the same as that used for ids in PLACE containers in SourceIdentity.
    """

    extended_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="extendedAddress"), pydantic.Field(alias="extendedAddress")
    ] = None
    formatted: typing.Optional[str] = None
    formatted_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="formattedType"),
        pydantic.Field(
            alias="formattedType",
            description="The `type` translated and formatted in the request locale. See go/people-api-howto/localization for details on how to usage.",
        ),
    ] = None
    """
    The `type` translated and formatted in the request locale. See go/people-api-howto/localization for details on how to usage.
    """

    locality: typing.Optional[str] = None
    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    po_box: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="poBox"), pydantic.Field(alias="poBox")
    ] = None
    point_spec: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiPointSpec],
        FieldMetadata(alias="pointSpec"),
        pydantic.Field(alias="pointSpec"),
    ] = None
    postal_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="postalCode"), pydantic.Field(alias="postalCode")
    ] = None
    region: typing.Optional[str] = None
    street_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="streetAddress"), pydantic.Field(alias="streetAddress")
    ] = None
    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of the address. The type can be free form or one of these predefined values: * `home` * `work` * `other`
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

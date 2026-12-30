

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_app_unique_info import AppsPeopleOzExternalMergedpeopleapiAppUniqueInfo
from .apps_people_oz_external_mergedpeopleapi_device_contact_extra_metadata import (
    AppsPeopleOzExternalMergedpeopleapiDeviceContactExtraMetadata,
)
from .apps_people_oz_external_mergedpeopleapi_raw_device_contact_analytical_info import (
    AppsPeopleOzExternalMergedpeopleapiRawDeviceContactAnalyticalInfo,
)
from .apps_people_oz_external_mergedpeopleapi_raw_device_contact_info_photo_type import (
    AppsPeopleOzExternalMergedpeopleapiRawDeviceContactInfoPhotoType,
)
from .social_graph_api_app_contact_data import SocialGraphApiAppContactData


class AppsPeopleOzExternalMergedpeopleapiRawDeviceContactInfo(UniversalBaseModel):
    """
    Raw device contact information.
    """

    account_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accountName"),
        pydantic.Field(alias="accountName", description='Account name of raw contact, e.g. "google@gmail.com".'),
    ] = None
    """
    Account name of raw contact, e.g. "google@gmail.com".
    """

    account_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accountType"),
        pydantic.Field(
            alias="accountType", description='Account type of raw contact, e.g. "com.google" or "com.linkedin.android".'
        ),
    ] = None
    """
    Account type of raw contact, e.g. "com.google" or "com.linkedin.android".
    """

    app_contact_data: typing_extensions.Annotated[
        typing.Optional[typing.List[SocialGraphApiAppContactData]],
        FieldMetadata(alias="appContactData"),
        pydantic.Field(
            alias="appContactData",
            description="The detailed app-specific endpoint data available for the given RawDeviceContactInfo instance. This proto should be used to obtain the list of actions and mimetypes supported by the third-party app. Design: go/3p-contact-upload",
        ),
    ] = None
    """
    The detailed app-specific endpoint data available for the given RawDeviceContactInfo instance. This proto should be used to obtain the list of actions and mimetypes supported by the third-party app. Design: go/3p-contact-upload
    """

    app_info: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiAppUniqueInfo],
        FieldMetadata(alias="appInfo"),
        pydantic.Field(
            alias="appInfo",
            description="The app-specific endpoint data needed for app action fulfillment. Usage of this field should be avoided on the server-side, and should use the more detailed |full_app_info| field. ",
        ),
    ] = None
    """
    The app-specific endpoint data needed for app action fulfillment. Usage of this field should be avoided on the server-side, and should use the more detailed |full_app_info| field. 
    """

    cross_device_allowed: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="crossDeviceAllowed"),
        pydantic.Field(
            alias="crossDeviceAllowed",
            description="If true, this raw contact can be used on other devices than the one it originated from. Assigned by the server.",
        ),
    ] = None
    """
    If true, this raw contact can be used on other devices than the one it originated from. Assigned by the server.
    """

    device_contact_metadata: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiDeviceContactExtraMetadata],
        FieldMetadata(alias="deviceContactMetadata"),
        pydantic.Field(alias="deviceContactMetadata", description="Extra metadata for this raw contact."),
    ] = None
    """
    Extra metadata for this raw contact.
    """

    google_contact_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="googleContactId"),
        pydantic.Field(alias="googleContactId", description="The focus contact id for Google contacts."),
    ] = None
    """
    The focus contact id for Google contacts.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The base64 serialized social.graph.peopleapi.proto.internal.RawDeviceContactId. This id should be used to correlate to field.metadata.encoded_container_id when the field.metadata.container_type is RAW_DEVICE_CONTACT The id also correlates to person.metadata.identity_info.source_id.id. For value format, see google3/social/graph/api/proto/main_merged_person.proto?q=symbol:SourceIdentity.id
    """

    photo_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiRawDeviceContactInfoPhotoType],
        FieldMetadata(alias="photoType"),
        pydantic.Field(alias="photoType", description="The type of photo from the device (if any)."),
    ] = None
    """
    The type of photo from the device (if any).
    """

    raw_contact_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawContactId"),
        pydantic.Field(alias="rawContactId", description="The id of the raw contact on the device."),
    ] = None
    """
    The id of the raw contact on the device.
    """

    raw_device_contact_analytical_info: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiRawDeviceContactAnalyticalInfo],
        FieldMetadata(alias="rawDeviceContactAnalyticalInfo"),
        pydantic.Field(
            alias="rawDeviceContactAnalyticalInfo",
            description="Only to be used by Romanesco team specifically for analytics.",
        ),
    ] = None
    """
    Only to be used by Romanesco team specifically for analytics.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

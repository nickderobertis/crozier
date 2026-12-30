

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_source_identity_container import (
    AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainer,
)
from .apps_people_oz_external_mergedpeopleapi_source_identity_container_type import (
    AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainerType,
)


class AppsPeopleOzExternalMergedpeopleapiSourceIdentity(UniversalBaseModel):
    """
    Id of a single source from the merged person.
    """

    container: typing.Optional[AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainer] = pydantic.Field(
        default=None
    )
    """
    The type of source. To be deprecated infavor of container_type
    """

    container_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainerType],
        FieldMetadata(alias="containerType"),
        pydantic.Field(alias="containerType", description="The type of the source."),
    ] = None
    """
    The type of the source.
    """

    deleted: typing.Optional[bool] = pydantic.Field(default=None)
    """
    In sync responses, indicates whether the identity source has been deleted. Not applicable to GOOGLE_GROUP.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The encoded id of the data source. This field correlates to PersonFieldMetadata.encoded_container_id. The possible values of this `id` field are as follows based on the value of the `container_type` field: CONTACT: Hex-encoded contact id. PROFILE: DOMAIN_PROFILE: GOOGLE_GROUP: NAMED_CHAT_ROOM: Focus-obfuscated Gaia ID. DOMAIN_CONTACT: Synthetic-contact id representing the domain shared contact. PLACE: Encoded PlaceId (go/javagoog/maps/api/places/util/PlaceIdEncoder.java) RAW_DEVICE_CONTACT: Pair of device_id and raw_contact_id, encoded as base64 serialized social.graph.peopleapi.proto.internal.RawDeviceContactId proto. CONTACT_ANNOTATION: Pair of annotation_id and event_timestamp, encoded as base64 serialized social.graph.peopleapi.proto.internal.ContactAnnotationId proto. -- DEPRECATED container types -- If the container is CIRCLE, then the id is going to be the synthetic- contact id representing the email-only circle member or gaia circle member for which the requester does not have a contact for.
    """

    last_updated: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastUpdated"),
        pydantic.Field(
            alias="lastUpdated",
            description="Last update timestamp of this source. NOTE: Only populated for CONTACT container type in Java PeopleAPI. Populated for CONTACT, PROFILE, DOMAIN_PROFILE in Sharpen implementation. NOTE: Not populated for GOOGLE_GROUP.",
        ),
    ] = None
    """
    Last update timestamp of this source. NOTE: Only populated for CONTACT container type in Java PeopleAPI. Populated for CONTACT, PROFILE, DOMAIN_PROFILE in Sharpen implementation. NOTE: Not populated for GOOGLE_GROUP.
    """

    last_updated_micros: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastUpdatedMicros"),
        pydantic.Field(
            alias="lastUpdatedMicros",
            description="**DEPRECATED** Please use `last_updated` field instead. Last update timestamp of this source in microseconds. NOTE: Only populated for CONTACT container type.",
        ),
    ] = None
    """
    **DEPRECATED** Please use `last_updated` field instead. Last update timestamp of this source in microseconds. NOTE: Only populated for CONTACT container type.
    """

    source_etag: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceEtag"),
        pydantic.Field(alias="sourceEtag", description="NOTE: Not populated for GOOGLE_GROUP."),
    ] = None
    """
    NOTE: Not populated for GOOGLE_GROUP.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_internal_communications_instantmessaging_v1id_type import (
    GoogleInternalCommunicationsInstantmessagingV1IdType,
)
from .google_internal_communications_instantmessaging_v1location_hint import (
    GoogleInternalCommunicationsInstantmessagingV1LocationHint,
)


class GoogleInternalCommunicationsInstantmessagingV1Id(UniversalBaseModel):
    """
    Id for message recipients, e.g. users, groups etc.
    """

    app: typing.Optional[str] = pydantic.Field(default=None)
    """
    app is the tachyon client application that generated or is to receive a message.
    """

    country_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="countryCode"),
        pydantic.Field(
            alias="countryCode",
            description='country_code is the E164_COUNTRY_CODE format country code for this id, used as a hint for its region. E.g, "+1" will be used for North America, "+86" will be used for China, etc. Should be filled only for RCS group id.',
        ),
    ] = None
    """
    country_code is the E164_COUNTRY_CODE format country code for this id, used as a hint for its region. E.g, "+1" will be used for North America, "+86" will be used for China, etc. Should be filled only for RCS group id.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    id is a unique (for this type and app) identifier of a message source or recipient.
    """

    location_hint: typing_extensions.Annotated[
        typing.Optional[GoogleInternalCommunicationsInstantmessagingV1LocationHint],
        FieldMetadata(alias="locationHint"),
        pydantic.Field(alias="locationHint", description="location_hint is used as a hint for the user's region."),
    ] = None
    """
    location_hint is used as a hint for the user's region.
    """

    routing_info_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="routingInfoToken"),
        pydantic.Field(
            alias="routingInfoToken",
            description="Raw byte array containing encoded routing information. Clients of Tachyon are expected to include the most recent routing_info_cookie that they have received from the server in the requests that they make. Its format is purposely opaque so that clients do not need to concern themselves with the content of this field. This field is expected to be used primarily by Tachygram clients for go/tachygram-groups to simplify the API contract for group operations while reducing the need for unnecessary lookups.",
        ),
    ] = None
    """
    Raw byte array containing encoded routing information. Clients of Tachyon are expected to include the most recent routing_info_cookie that they have received from the server in the requests that they make. Its format is purposely opaque so that clients do not need to concern themselves with the content of this field. This field is expected to be used primarily by Tachygram clients for go/tachygram-groups to simplify the API contract for group operations while reducing the need for unnecessary lookups.
    """

    type: typing.Optional[GoogleInternalCommunicationsInstantmessagingV1IdType] = pydantic.Field(default=None)
    """
    type defines what the id field contains, e.g. phone number, Fi-number, Gaia ID etc.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

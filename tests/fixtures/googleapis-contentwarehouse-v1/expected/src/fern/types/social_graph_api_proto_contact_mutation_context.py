

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_android_device_info import SocialGraphApiProtoAndroidDeviceInfo
from .social_graph_api_proto_contact_mutation_context_source import SocialGraphApiProtoContactMutationContextSource
from .social_graph_api_proto_host_app_info import SocialGraphApiProtoHostAppInfo
from .social_graph_api_proto_third_party_info import SocialGraphApiProtoThirdPartyInfo


class SocialGraphApiProtoContactMutationContext(UniversalBaseModel):
    """
    This message is the generic mutation message which will encapsulate the fields which are shared between the create, update, and delete actions, including source of change, timestamp, and metadata messages passed in from the source for any source specific data (such as phone name/model from FSA).
    """

    android_device_info: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoAndroidDeviceInfo],
        FieldMetadata(alias="androidDeviceInfo"),
        pydantic.Field(
            alias="androidDeviceInfo",
            description="Android device info should always be set when using either ANDROID_FSA1 or ANDROID_FSA2 as the source of the delete.",
        ),
    ] = None
    """
    Android device info should always be set when using either ANDROID_FSA1 or ANDROID_FSA2 as the source of the delete.
    """

    host_app_info: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoHostAppInfo],
        FieldMetadata(alias="hostAppInfo"),
        pydantic.Field(
            alias="hostAppInfo",
            description="Host app info should always be set when using CONTACTS_COMPANION as the source.",
        ),
    ] = None
    """
    Host app info should always be set when using CONTACTS_COMPANION as the source.
    """

    source: typing.Optional[SocialGraphApiProtoContactMutationContextSource] = pydantic.Field(default=None)
    """
    The source of a mutate should provide all needed information a user should know, and should be enough information for the front end to generate a proper human readable string to describe the mutate to the user.
    """

    third_party_info: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoThirdPartyInfo],
        FieldMetadata(alias="thirdPartyInfo"),
        pydantic.Field(
            alias="thirdPartyInfo",
            description="Third party info should always be set when using THIRD_PARTY as the source.",
        ),
    ] = None
    """
    Third party info should always be set when using THIRD_PARTY as the source.
    """

    timestamp: typing.Optional[str] = pydantic.Field(default=None)
    """
    Timestamp representing when the contact was mutated. This should not be set on write, as it is the job of focus backend to determine this timestamp. This field will be populated on read with the data written by FBS.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

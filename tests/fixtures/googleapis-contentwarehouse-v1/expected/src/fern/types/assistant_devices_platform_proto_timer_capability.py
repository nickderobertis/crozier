

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_duration import AssistantApiDuration


class AssistantDevicesPlatformProtoTimerCapability(UniversalBaseModel):
    """
    Capability with regard to support of timers by the client.
    """

    max_supported_extended_timer_duration: typing_extensions.Annotated[
        typing.Optional[AssistantApiDuration],
        FieldMetadata(alias="maxSupportedExtendedTimerDuration"),
        pydantic.Field(
            alias="maxSupportedExtendedTimerDuration",
            description="Maximum extended timer duration supported by the client. The extended timer duration is the total start-to-finish duration after an AddTimeToTimer operation. E.g. if a user sets a timer for 30 minutes, and later adds 10 minutes, the extended duration is 40 minutes. Zero or unset indicates no maximum limit.",
        ),
    ] = None
    """
    Maximum extended timer duration supported by the client. The extended timer duration is the total start-to-finish duration after an AddTimeToTimer operation. E.g. if a user sets a timer for 30 minutes, and later adds 10 minutes, the extended duration is 40 minutes. Zero or unset indicates no maximum limit.
    """

    max_supported_timer_duration: typing_extensions.Annotated[
        typing.Optional[AssistantApiDuration],
        FieldMetadata(alias="maxSupportedTimerDuration"),
        pydantic.Field(
            alias="maxSupportedTimerDuration",
            description="Maximum timer duration supported by the client. Zero or unset indicates no maximum limit.",
        ),
    ] = None
    """
    Maximum timer duration supported by the client. Zero or unset indicates no maximum limit.
    """

    max_supported_timers: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxSupportedTimers"),
        pydantic.Field(
            alias="maxSupportedTimers",
            description="Maximum number of timers that can be created on the client. Zero or unset indicates no maximum limit.",
        ),
    ] = None
    """
    Maximum number of timers that can be created on the client. Zero or unset indicates no maximum limit.
    """

    supports_mutate_action: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsMutateAction"),
        pydantic.Field(
            alias="supportsMutateAction",
            description="Whether the client supports the MUTATE timer action. If this is false, mutate operations may be handled by sending a pair of REMOVE and CREATE timer actions to replace the existing timer instead of mutating it.",
        ),
    ] = None
    """
    Whether the client supports the MUTATE timer action. If this is false, mutate operations may be handled by sending a pair of REMOVE and CREATE timer actions to replace the existing timer instead of mutating it.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

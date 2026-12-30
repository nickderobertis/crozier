

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_devices_platform_proto_arg_spec import AssistantDevicesPlatformProtoArgSpec


class AssistantDevicesPlatformProtoTriggerCondition(UniversalBaseModel):
    """
    A TriggerCondition is described as a set of states which must be met by the device. It also includes instructions to the Assistant on what kind of response to execute when the condition is not met.
    """

    required_state_values: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, AssistantDevicesPlatformProtoArgSpec]],
        FieldMetadata(alias="requiredStateValues"),
        pydantic.Field(
            alias="requiredStateValues",
            description='The map of state keys along with their values which must be returned by the device, for example to start the dishwasher you may require states: {"door": "CLOSED", "detergent_status": "READY"}.',
        ),
    ] = None
    """
    The map of state keys along with their values which must be returned by the device, for example to start the dishwasher you may require states: {"door": "CLOSED", "detergent_status": "READY"}.
    """

    simple_tts: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="simpleTts"),
        pydantic.Field(alias="simpleTts", description="A simple TTS to play."),
    ] = None
    """
    A simple TTS to play.
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    Refers to a defined ConditionalResult keyed by its status. It could be a built-in or custom ConditionalResult for this Intent. Note: the states provided by the device MUST contain all of the states required by the ConditionalResult.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

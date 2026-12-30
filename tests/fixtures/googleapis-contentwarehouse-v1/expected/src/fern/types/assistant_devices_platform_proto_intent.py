

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_devices_platform_proto_arg_spec import AssistantDevicesPlatformProtoArgSpec
from .assistant_devices_platform_proto_execution_config import AssistantDevicesPlatformProtoExecutionConfig
from .assistant_devices_platform_proto_security_config import AssistantDevicesPlatformProtoSecurityConfig
from .assistant_devices_platform_proto_trigger_condition import AssistantDevicesPlatformProtoTriggerCondition


class AssistantDevicesPlatformProtoIntent(UniversalBaseModel):
    """
    An intent configures the behavior of a device action for this device. Next ID: 7
    """

    arg_specs: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, AssistantDevicesPlatformProtoArgSpec]],
        FieldMetadata(alias="argSpecs"),
        pydantic.Field(
            alias="argSpecs",
            description="List of arguments associated this intent. Each of which depends a template for the expected argument.",
        ),
    ] = None
    """
    List of arguments associated this intent. Each of which depends a template for the expected argument.
    """

    execution_config: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoExecutionConfig],
        FieldMetadata(alias="executionConfig"),
        pydantic.Field(alias="executionConfig", description="Instructions for the routing of this Intent."),
    ] = None
    """
    Instructions for the routing of this Intent.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the intent.
    """

    provided_data_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="providedDataNames"),
        pydantic.Field(
            alias="providedDataNames",
            description="List of provided data names used by this intent. Note that some built-in intents will not function properly without provided data, such as `action.intent.SwitchChannel` or `action.intent.AppSelector`.",
        ),
    ] = None
    """
    List of provided data names used by this intent. Note that some built-in intents will not function properly without provided data, such as `action.intent.SwitchChannel` or `action.intent.AppSelector`.
    """

    security_config: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoSecurityConfig],
        FieldMetadata(alias="securityConfig"),
        pydantic.Field(alias="securityConfig", description="Security configuration for this Intent."),
    ] = None
    """
    Security configuration for this Intent.
    """

    trigger_conditions: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantDevicesPlatformProtoTriggerCondition]],
        FieldMetadata(alias="triggerConditions"),
        pydantic.Field(
            alias="triggerConditions",
            description='The conditions which must be met by the device before executing this Intent. More than one can be provided, in which case the conditions operate with the "AND" operator, i.e. the first condition which is failed will be used to restrict the execution of this Intent.',
        ),
    ] = None
    """
    The conditions which must be met by the device before executing this Intent. More than one can be provided, in which case the conditions operate with the "AND" operator, i.e. the first condition which is failed will be used to restrict the execution of this Intent.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

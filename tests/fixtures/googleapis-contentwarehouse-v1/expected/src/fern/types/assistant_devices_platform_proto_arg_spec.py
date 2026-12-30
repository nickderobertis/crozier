

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_devices_platform_proto_arg_spec_type import AssistantDevicesPlatformProtoArgSpecType
from .assistant_devices_platform_proto_int_value_spec import AssistantDevicesPlatformProtoIntValueSpec
from .assistant_devices_platform_proto_option_value_spec import AssistantDevicesPlatformProtoOptionValueSpec


class AssistantDevicesPlatformProtoArgSpec(UniversalBaseModel):
    int_value_spec: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoIntValueSpec],
        FieldMetadata(alias="intValueSpec"),
        pydantic.Field(alias="intValueSpec"),
    ] = None
    option_value_spec: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoOptionValueSpec],
        FieldMetadata(alias="optionValueSpec"),
        pydantic.Field(alias="optionValueSpec"),
    ] = None
    type: typing.Optional[AssistantDevicesPlatformProtoArgSpecType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

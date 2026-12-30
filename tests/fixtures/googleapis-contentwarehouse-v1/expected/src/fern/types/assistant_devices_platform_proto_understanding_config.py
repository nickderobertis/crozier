

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_devices_platform_proto_understanding_config_nlu_level import (
    AssistantDevicesPlatformProtoUnderstandingConfigNluLevel,
)


class AssistantDevicesPlatformProtoUnderstandingConfig(UniversalBaseModel):
    """
    Specifies the NLU level that Google performs, which determines the request format sent to the 3P cloud.
    """

    nlu_level: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoUnderstandingConfigNluLevel],
        FieldMetadata(alias="nluLevel"),
        pydantic.Field(alias="nluLevel", description="Specifies the NLU level for the intent."),
    ] = None
    """
    Specifies the NLU level for the intent.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_client_op_properties_provider_open_client_op_property import (
    AssistantApiClientOpPropertiesProviderOpenClientOpProperty,
)


class AssistantDevicesPlatformProtoProviderOpenCapability(UniversalBaseModel):
    client_op_property: typing_extensions.Annotated[
        typing.Optional[AssistantApiClientOpPropertiesProviderOpenClientOpProperty],
        FieldMetadata(alias="clientOpProperty"),
        pydantic.Field(alias="clientOpProperty"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

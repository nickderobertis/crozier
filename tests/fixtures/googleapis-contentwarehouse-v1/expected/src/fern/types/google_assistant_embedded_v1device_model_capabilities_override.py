

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleAssistantEmbeddedV1DeviceModelCapabilitiesOverride(UniversalBaseModel):
    """
    Device model capabilities override from client.
    """

    device_model_capabilities: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceModelCapabilities"),
        pydantic.Field(alias="deviceModelCapabilities", description="Device model capabilities from client."),
    ] = None
    """
    Device model capabilities from client.
    """

    update_mask: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="updateMask"),
        pydantic.Field(
            alias="updateMask",
            description="If present, overrides only fields specified in the mask. When doing so, selected message and repeated fields will be replaced rather than merged. Performs a regular proto MergeFrom if no mask is specified.",
        ),
    ] = None
    """
    If present, overrides only fields specified in the mask. When doing so, selected message and repeated fields will be replaced rather than merged. Performs a regular proto MergeFrom if no mask is specified.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_communication_ui_capabilities_fluid_actions_ui_type import (
    AssistantApiCommunicationUiCapabilitiesFluidActionsUiType,
)


class AssistantApiCommunicationUiCapabilities(UniversalBaseModel):
    """
    UI capabilities for the surfaces rendering Comms features. See go/rohan-comms-fluid-actions-customization.
    """

    fluid_actions_ui_type: typing_extensions.Annotated[
        typing.Optional[AssistantApiCommunicationUiCapabilitiesFluidActionsUiType],
        FieldMetadata(alias="fluidActionsUiType"),
        pydantic.Field(alias="fluidActionsUiType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

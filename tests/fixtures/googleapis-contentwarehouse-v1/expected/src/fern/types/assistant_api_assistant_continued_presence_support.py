

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_assistant_continued_presence_support_plate_support import (
    AssistantApiAssistantContinuedPresenceSupportPlateSupport,
)


class AssistantApiAssistantContinuedPresenceSupport(UniversalBaseModel):
    plate_support: typing_extensions.Annotated[
        typing.Optional[AssistantApiAssistantContinuedPresenceSupportPlateSupport],
        FieldMetadata(alias="plateSupport"),
        pydantic.Field(
            alias="plateSupport",
            description="Indicates in what cases assistant continued presence can be shown as a plate. This field is white-listed as being PII-free. Please do not add PII here.",
        ),
    ] = None
    """
    Indicates in what cases assistant continued presence can be shown as a plate. This field is white-listed as being PII-free. Please do not add PII here.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

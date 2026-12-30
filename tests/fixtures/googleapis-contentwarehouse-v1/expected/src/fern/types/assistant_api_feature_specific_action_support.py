

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiFeatureSpecificActionSupport(UniversalBaseModel):
    clarification_data_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="clarificationDataSupported"),
        pydantic.Field(
            alias="clarificationDataSupported",
            description="Whether client supports clarification suggestion chip to be displayed see |assistant.suggestions.ClarificationData|",
        ),
    ] = None
    """
    Whether client supports clarification suggestion chip to be displayed see |assistant.suggestions.ClarificationData|
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

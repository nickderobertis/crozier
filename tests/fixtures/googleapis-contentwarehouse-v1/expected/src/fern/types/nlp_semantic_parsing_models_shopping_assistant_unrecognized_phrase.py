

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingModelsShoppingAssistantUnrecognizedPhrase(UniversalBaseModel):
    """
    A span in a user query that could not be identified as any other type of `Phrase`.
    """

    raw_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="rawText"), pydantic.Field(alias="rawText")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

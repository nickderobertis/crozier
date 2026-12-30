

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingModelsShoppingAssistantProductMediaProductMediaAttributeValue(UniversalBaseModel):
    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The knowledge graph identifier for the attribute
    """

    raw_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawText"),
        pydantic.Field(alias="rawText", description="Raw text of the media attribute (eg. author)"),
    ] = None
    """
    Raw text of the media attribute (eg. author)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

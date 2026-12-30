

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_entity_source_data_entity_sources_item import (
    NlpSemanticParsingEntitySourceDataEntitySourcesItem,
)


class NlpSemanticParsingEntitySourceData(UniversalBaseModel):
    entity_sources: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingEntitySourceDataEntitySourcesItem]],
        FieldMetadata(alias="entitySources"),
        pydantic.Field(
            alias="entitySources", description="Indicates backends from which parts of an entity were retrieved."
        ),
    ] = None
    """
    Indicates backends from which parts of an entity were retrieved.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

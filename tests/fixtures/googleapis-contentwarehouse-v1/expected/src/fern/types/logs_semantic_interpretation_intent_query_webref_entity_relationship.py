

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .logs_semantic_interpretation_intent_query_entity_link_metadata import (
    LogsSemanticInterpretationIntentQueryEntityLinkMetadata,
)


class LogsSemanticInterpretationIntentQueryWebrefEntityRelationship(UniversalBaseModel):
    """
    Logs version of the repository_webref.WebrefEntityRelationship proto Used to represent QRef implications
    """

    entity_index: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="entityIndex"), pydantic.Field(alias="entityIndex")
    ] = None
    link_metadata: typing_extensions.Annotated[
        typing.Optional[LogsSemanticInterpretationIntentQueryEntityLinkMetadata],
        FieldMetadata(alias="linkMetadata"),
        pydantic.Field(alias="linkMetadata"),
    ] = None
    link_weight: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="linkWeight"), pydantic.Field(alias="linkWeight")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

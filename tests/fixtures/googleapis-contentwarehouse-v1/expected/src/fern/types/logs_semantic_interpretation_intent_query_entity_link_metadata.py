

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .logs_semantic_interpretation_intent_query_link_kind_flags import (
    LogsSemanticInterpretationIntentQueryLinkKindFlags,
)
from .logs_semantic_interpretation_intent_query_link_kind_info import LogsSemanticInterpretationIntentQueryLinkKindInfo


class LogsSemanticInterpretationIntentQueryEntityLinkMetadata(UniversalBaseModel):
    """
    Logs version of the repository_webref.EntityLinkMetadata proto Used to represent QRef implications
    """

    aggregate_flags: typing_extensions.Annotated[
        typing.Optional[LogsSemanticInterpretationIntentQueryLinkKindFlags],
        FieldMetadata(alias="aggregateFlags"),
        pydantic.Field(alias="aggregateFlags"),
    ] = None
    kind_info: typing_extensions.Annotated[
        typing.Optional[typing.List[LogsSemanticInterpretationIntentQueryLinkKindInfo]],
        FieldMetadata(alias="kindInfo"),
        pydantic.Field(alias="kindInfo"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

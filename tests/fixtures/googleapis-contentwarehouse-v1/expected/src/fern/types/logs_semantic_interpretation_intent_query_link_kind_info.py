

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .logs_semantic_interpretation_intent_query_link_kind_flags import (
    LogsSemanticInterpretationIntentQueryLinkKindFlags,
)


class LogsSemanticInterpretationIntentQueryLinkKindInfo(UniversalBaseModel):
    """
    Logs version of the repository_webref.LinkKindInfo proto Used to represent QRef implications
    """

    flags: typing.Optional[LogsSemanticInterpretationIntentQueryLinkKindFlags] = None
    kc_link_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="kcLinkName"),
        pydantic.Field(alias="kcLinkName", description="Not set for a while."),
    ] = None
    """
    Not set for a while.
    """

    topic_property_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="topicPropertyName"), pydantic.Field(alias="topicPropertyName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

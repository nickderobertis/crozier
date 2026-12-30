

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .knowledge_answers_intent_query_location_markers_signals_type import (
    KnowledgeAnswersIntentQueryLocationMarkersSignalsType,
)


class KnowledgeAnswersIntentQueryLocationMarkersSignals(UniversalBaseModel):
    """
    Signals from LightweightToken. The span for an argument may have been extended to include lightweight token markers such as FROM or TO. This signal provides the semantics for the range extension.
    """

    type: typing.Optional[KnowledgeAnswersIntentQueryLocationMarkersSignalsType] = pydantic.Field(default=None)
    """
    The type of the lightweight token match.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

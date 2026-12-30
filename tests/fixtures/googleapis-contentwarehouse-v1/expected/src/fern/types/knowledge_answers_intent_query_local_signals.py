

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_local_result_signals import KnowledgeAnswersIntentQueryLocalResultSignals


class KnowledgeAnswersIntentQueryLocalSignals(UniversalBaseModel):
    """
    A message that stores information about Local results to be used in the Packer for Local Categorical derived intent deduplication and conformance.
    """

    local_result_signals: typing_extensions.Annotated[
        typing.Optional[typing.List[KnowledgeAnswersIntentQueryLocalResultSignals]],
        FieldMetadata(alias="localResultSignals"),
        pydantic.Field(alias="localResultSignals", description="Signals relating to each Local result."),
    ] = None
    """
    Signals relating to each Local result.
    """

    min_salient_term_similarity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="minSalientTermSimilarity"),
        pydantic.Field(
            alias="minSalientTermSimilarity", description="Minimum salient term similarity between Local results."
        ),
    ] = None
    """
    Minimum salient term similarity between Local results.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(KnowledgeAnswersIntentQueryLocalSignals)



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_collection_score_score_type import (
    KnowledgeAnswersIntentQueryCollectionScoreScoreType,
)


class KnowledgeAnswersIntentQueryCollectionScore(UniversalBaseModel):
    score_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryCollectionScoreScoreType],
        FieldMetadata(alias="scoreType"),
        pydantic.Field(alias="scoreType"),
    ] = None
    score_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="scoreValue"), pydantic.Field(alias="scoreValue")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

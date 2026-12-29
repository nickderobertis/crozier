

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_response_meaning_signals_answers_header_signals_answers_value_gender import (
    KnowledgeAnswersIntentQueryResponseMeaningSignalsAnswersHeaderSignalsAnswersValueGender,
)


class KnowledgeAnswersIntentQueryResponseMeaningSignalsAnswersHeaderSignals(UniversalBaseModel):
    answers_value_gender: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryResponseMeaningSignalsAnswersHeaderSignalsAnswersValueGender],
        FieldMetadata(alias="answersValueGender"),
        pydantic.Field(alias="answersValueGender"),
    ] = None
    num_answers: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="numAnswers"), pydantic.Field(alias="numAnswers")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

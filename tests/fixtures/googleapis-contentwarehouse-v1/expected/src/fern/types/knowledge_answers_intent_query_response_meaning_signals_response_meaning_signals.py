

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_response_meaning_signals_answers_header_signals import (
    KnowledgeAnswersIntentQueryResponseMeaningSignalsAnswersHeaderSignals,
)
from .knowledge_answers_intent_query_response_meaning_signals_response_meaning_signals_response_meaning_application import (
    KnowledgeAnswersIntentQueryResponseMeaningSignalsResponseMeaningSignalsResponseMeaningApplication,
)


class KnowledgeAnswersIntentQueryResponseMeaningSignalsResponseMeaningSignals(UniversalBaseModel):
    """
    SRM signal data. Properties here should be nonsemantic. Semantic properties should be modeled directly in the SRM.
    """

    answers_header_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryResponseMeaningSignalsAnswersHeaderSignals],
        FieldMetadata(alias="answersHeaderSignals"),
        pydantic.Field(alias="answersHeaderSignals", description="Signals that are used to generate answers header."),
    ] = None
    """
    Signals that are used to generate answers header.
    """

    property_value: typing_extensions.Annotated[
        typing.Optional[typing.List["FreebasePropertyValue"]],
        FieldMetadata(alias="propertyValue"),
        pydantic.Field(alias="propertyValue"),
    ] = None
    response_meaning_application: typing_extensions.Annotated[
        typing.Optional[
            KnowledgeAnswersIntentQueryResponseMeaningSignalsResponseMeaningSignalsResponseMeaningApplication
        ],
        FieldMetadata(alias="responseMeaningApplication"),
        pydantic.Field(
            alias="responseMeaningApplication",
            description="The intended application this response meaning is used for. It is intended for downstream dispatching.",
        ),
    ] = None
    """
    The intended application this response meaning is used for. It is intended for downstream dispatching.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .freebase_nested_struct import FreebaseNestedStruct
from .freebase_property_value import FreebasePropertyValue
from .freebase_topic import FreebaseTopic
from .freebase_value import FreebaseValue

update_forward_refs(
    KnowledgeAnswersIntentQueryResponseMeaningSignalsResponseMeaningSignals,
    FreebaseNestedStruct=FreebaseNestedStruct,
    FreebasePropertyValue=FreebasePropertyValue,
    FreebaseTopic=FreebaseTopic,
    FreebaseValue=FreebaseValue,
)



from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .travel_flights_airline_config import TravelFlightsAirlineConfig


class NlpSemanticParsingPersonalIntelligenceEntity(UniversalBaseModel):
    """
    This message should be wire-equivalent to the Entity proto defined in nlp/semantic_parsing/models/personal_intelligence.proto. The message is cloned here to allow legacy intents to extract entities to slots; trying to add Entity to knowledge_answers::intent_query::ArgumentValue creates a BUILD dependency loop. For the proto used for GwsLogs, see logs/proto/knowledge/interpretation/personal_intelligence.proto.
    """

    airline_config: typing_extensions.Annotated[
        typing.Optional[TravelFlightsAirlineConfig],
        FieldMetadata(alias="airlineConfig"),
        pydantic.Field(
            alias="airlineConfig", description="Used if the entity is an airline with an airline annotation."
        ),
    ] = None
    """
    Used if the entity is an airline with an airline annotation.
    """

    eval_data: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingAnnotationEvalData"],
        FieldMetadata(alias="evalData"),
        pydantic.Field(
            alias="evalData",
            description="Required, but should only be used inside Aqua. Must not be used by outside clients!!",
        ),
    ] = None
    """
    Required, but should only be used inside Aqua. Must not be used by outside clients!!
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    raw string representation
    """

    qref_annotation: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingQRefAnnotation"],
        FieldMetadata(alias="qrefAnnotation"),
        pydantic.Field(alias="qrefAnnotation"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_annotation_eval_data import NlpSemanticParsingAnnotationEvalData
from .nlp_semantic_parsing_q_ref_annotation import NlpSemanticParsingQRefAnnotation

update_forward_refs(
    NlpSemanticParsingPersonalIntelligenceEntity,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
    NlpSemanticParsingQRefAnnotation=NlpSemanticParsingQRefAnnotation,
)

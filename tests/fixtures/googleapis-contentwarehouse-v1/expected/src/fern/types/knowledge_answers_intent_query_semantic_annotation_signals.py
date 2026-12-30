

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .knowledge_answers_intent_query_semantic_annotation_signals_feature import (
    KnowledgeAnswersIntentQuerySemanticAnnotationSignalsFeature,
)


class KnowledgeAnswersIntentQuerySemanticAnnotationSignals(UniversalBaseModel):
    """
    Signals associated with nlp_ig::v1::SemanticAnnotator.
    """

    category: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the subgrammar category this annotation is associated with.
    """

    domain: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the subgrammar domain.
    """

    features: typing.Optional[typing.List[KnowledgeAnswersIntentQuerySemanticAnnotationSignalsFeature]] = None
    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Numeric value associated with each subgrammar annotation. Used for in-domain ranking inside the Aqua Analyzer. This field is not guaranteed to be in any range. Furthermore, this field should never be compared for annotations with differing 'domain' value. The field is included here for making the Aqua Analyzer work with subgrammar annotations that have been generated in a different Aqua Analyzer (typically by TUIG SemanticAnnotationServlet). TL;DR: Consumers of this message are STRONGLY DISCOURAGED from using this field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

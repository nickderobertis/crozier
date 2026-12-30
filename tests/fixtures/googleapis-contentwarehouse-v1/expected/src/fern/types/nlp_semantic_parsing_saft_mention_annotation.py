

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_semantic_parsing_saft_coreference import NlpSemanticParsingSaftCoreference
from .nlp_semantic_parsing_saft_measure import NlpSemanticParsingSaftMeasure
from .nlp_semantic_parsing_saft_span import NlpSemanticParsingSaftSpan


class NlpSemanticParsingSaftMentionAnnotation(UniversalBaseModel):
    """
    SaftMentionAnnotation(s) are used to identify a sub-span of the input with some semantic relevance, for example PER (Person), LOC (Locations) or measure etc. Each SaftMentionAnnotation will have exactly one non-empty field.
    """

    coreference: typing.Optional[NlpSemanticParsingSaftCoreference] = pydantic.Field(default=None)
    """
    Annotations for spans that are resolved coreference mentions.
    """

    entity: typing.Optional[NlpSemanticParsingSaftSpan] = pydantic.Field(default=None)
    """
    Annotations for spans like "san francisco giants".
    """

    measure: typing.Optional[NlpSemanticParsingSaftMeasure] = pydantic.Field(default=None)
    """
    Annotations for spans "53 pounds".
    """

    title: typing.Optional[NlpSemanticParsingSaftSpan] = pydantic.Field(default=None)
    """
    Annotations for spans like "the president of the United States".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

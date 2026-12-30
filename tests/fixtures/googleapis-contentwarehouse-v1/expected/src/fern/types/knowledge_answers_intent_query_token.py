

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_token_provenance import KnowledgeAnswersIntentQueryTokenProvenance
from .knowledge_answers_intent_query_token_synonym import KnowledgeAnswersIntentQueryTokenSynonym


class KnowledgeAnswersIntentQueryToken(UniversalBaseModel):
    """
    A token represents an ngram with relevant information about it. If the token is a context phrase, it will have a prior score associated with it. The prior is computed via knowledge/answers/query_generalization/ word_prior/word_prior_from_examples_lib.cc, and ranges between 0 and 1. Stopwords and intent tokens (primary and component) have a score of 1.0.
    """

    eval_data: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingAnnotationEvalData"],
        FieldMetadata(alias="evalData"),
        pydantic.Field(
            alias="evalData",
            description="This field is used inside Aqua and outside Aqua for identifying the token indices and/or byte offsets of this Token.",
        ),
    ] = None
    """
    This field is used inside Aqua and outside Aqua for identifying the token indices and/or byte offsets of this Token.
    """

    ngram: typing.Optional[str] = pydantic.Field(default=None)
    """
    |ngram| should be populated with a string from the raw query, not the normalized tokens. E.g. The ngram in the ignored token for the Height intent on the query [Height of barack obama], will be "Height". The ngram in the ignored token for the Videos intent on the query [vidéos] will be "vidéos".
    """

    parsed_due_to_experiment: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="parsedDueToExperiment"),
        pydantic.Field(
            alias="parsedDueToExperiment",
            description="Experiments that caused this Token to parse, without which this would not have parsed.",
        ),
    ] = None
    """
    Experiments that caused this Token to parse, without which this would not have parsed.
    """

    prior: typing.Optional[float] = None
    provenance: typing.Optional[KnowledgeAnswersIntentQueryTokenProvenance] = None
    provenance_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="provenanceId"),
        pydantic.Field(
            alias="provenanceId",
            description="Unique identifiers for the provenance of this token, for example, NLP Repository Example IDs.",
        ),
    ] = None
    """
    Unique identifiers for the provenance of this token, for example, NLP Repository Example IDs.
    """

    provenance_language: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="provenanceLanguage"), pydantic.Field(alias="provenanceLanguage")
    ] = None
    synonyms: typing.Optional[typing.List[KnowledgeAnswersIntentQueryTokenSynonym]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_annotation_eval_data import NlpSemanticParsingAnnotationEvalData

update_forward_refs(
    KnowledgeAnswersIntentQueryToken, NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData
)

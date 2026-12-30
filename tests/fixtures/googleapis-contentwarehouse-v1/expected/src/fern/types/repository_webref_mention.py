

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .proto2bridge_message_set import Proto2BridgeMessageSet
from .repository_webref_concept_name_metadata import RepositoryWebrefConceptNameMetadata
from .repository_webref_detailed_mention_scores import RepositoryWebrefDetailedMentionScores
from .repository_webref_lexical_annotation import RepositoryWebrefLexicalAnnotation
from .repository_webref_lightweight_tokens_per_mention_lightweight_token import (
    RepositoryWebrefLightweightTokensPerMentionLightweightToken,
)
from .repository_webref_mention_additional_explained_range import RepositoryWebrefMentionAdditionalExplainedRange
from .repository_webref_mention_compound_mention import RepositoryWebrefMentionCompoundMention
from .repository_webref_mention_debug_info import RepositoryWebrefMentionDebugInfo
from .repository_webref_mention_eval_info import RepositoryWebrefMentionEvalInfo
from .repository_webref_personalization_context_outputs import RepositoryWebrefPersonalizationContextOutputs
from .repository_webref_sub_segment_index import RepositoryWebrefSubSegmentIndex


class RepositoryWebrefMention(UniversalBaseModel):
    """
    Multiple entities can be identified on a document or query. Each entity can be mentioned several times in different positions on the document or query. This message describes a single mention of the entity. Note that a mention can be either explicit or implicit mentions. All explicit mentions refer to exact range in the document where the entity occurred, but implicit mentions may or may not have corresponding range. Next available tag number: 40
    """

    added_by_close_answers: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="addedByCloseAnswers"),
        pydantic.Field(
            alias="addedByCloseAnswers",
            description="Whether this mention was created by CloseAnswers on Postref. This bit is populated into corresponding intent_query through Aqua.",
        ),
    ] = None
    """
    Whether this mention was created by CloseAnswers on Postref. This bit is populated into corresponding intent_query through Aqua.
    """

    additional_explained_range: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefMentionAdditionalExplainedRange]],
        FieldMetadata(alias="additionalExplainedRange"),
        pydantic.Field(
            alias="additionalExplainedRange",
            description="If the mention's range is discontinuous, additional ranges that are a part of the mention but are not included in the begin/end range above.",
        ),
    ] = None
    """
    If the mention's range is discontinuous, additional ranges that are a part of the mention but are not included in the begin/end range above.
    """

    begin: typing.Optional[int] = pydantic.Field(default=None)
    """
    The [begin, end) byte offset, compatible with the Goldmine DocState representation. - For CONTENT, TITLE, META_CONTENT_TAG and IMG_ALT_TAG segments, the offsets are relative to the beginning of the document content. - For ANCHOR, QUERY, URL, IMAGE_QUERY, CONTEXT_ENTITY, CONTEXT_QUERY, SPORE_GRAPH, INSTANT_QUERY and VIDEO_TRANSCRIPT segments, the offsets are relative to the beginning of the corresponding (sub-)segment or text from doc attachment. The (indexing.annotations.goldmine) options are marks for Goldmine AnnotationsFinder to locate begin and end offsets in order to extract them
    """

    begin_token_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="beginTokenIndex"),
        pydantic.Field(
            alias="beginTokenIndex",
            description='The [begin end) token offsets in the Goldmine DocState. They follow similar rules as "begin" and "end" above, but for tokens rather than byte offsets. These fields are currently only populated by the query annotator.',
        ),
    ] = None
    """
    The [begin end) token offsets in the Goldmine DocState. They follow similar rules as "begin" and "end" above, but for tokens rather than byte offsets. These fields are currently only populated by the query annotator.
    """

    compound_mention: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefMentionCompoundMention]],
        FieldMetadata(alias="compoundMention"),
        pydantic.Field(
            alias="compoundMention",
            description="For a compound mention, the references to the entity and mention of the components. Each compound_mention claims one or more 'mrf' fields from the WebrefEntity owning this mention. Use QueryJoinToMeaningStructConverter to expand compound mentions into complete MRF.",
        ),
    ] = None
    """
    For a compound mention, the references to the entity and mention of the components. Each compound_mention claims one or more 'mrf' fields from the WebrefEntity owning this mention. Use QueryJoinToMeaningStructConverter to expand compound mentions into complete MRF.
    """

    confidence_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="confidenceScore"),
        pydantic.Field(
            alias="confidenceScore",
            description="A probabilistic score describing how certain the annotator is that this exact range in the document or query refers to the entity. Probability that a mention is correct corresponds to confidence score roughly as follows: 0.3 -> 75% 0.5 -> 87% 0.7 -> 89% 0.9 -> 94% 1.0 -> 98% However if you consider all mentions with a score above 0.3, then most of these will have scores close to 1, so the overall precision of these mentions is around 95%.",
        ),
    ] = None
    """
    A probabilistic score describing how certain the annotator is that this exact range in the document or query refers to the entity. Probability that a mention is correct corresponds to confidence score roughly as follows: 0.3 -> 75% 0.5 -> 87% 0.7 -> 89% 0.9 -> 94% 1.0 -> 98% However if you consider all mentions with a score above 0.3, then most of these will have scores close to 1, so the overall precision of these mentions is around 95%.
    """

    debug_info: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefMentionDebugInfo],
        FieldMetadata(alias="debugInfo"),
        pydantic.Field(alias="debugInfo", description="Debug information."),
    ] = None
    """
    Debug information.
    """

    detailed_mention_scores: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefDetailedMentionScores],
        FieldMetadata(alias="detailedMentionScores"),
        pydantic.Field(alias="detailedMentionScores", description="Additional detailed scores about this mention."),
    ] = None
    """
    Additional detailed scores about this mention.
    """

    end: typing.Optional[int] = None
    end_token_index: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="endTokenIndex"), pydantic.Field(alias="endTokenIndex")
    ] = None
    eval_info: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefMentionEvalInfo],
        FieldMetadata(alias="evalInfo"),
        pydantic.Field(
            alias="evalInfo",
            description="Information used by the evaluation tools to mark mentions annotations as correct/incorrect. This will never be annotated in production (would be nice if was, though :-)).",
        ),
    ] = None
    """
    Information used by the evaluation tools to mark mentions annotations as correct/incorrect. This will never be annotated in production (would be nice if was, though :-)).
    """

    interpretation_number: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="interpretationNumber"),
        pydantic.Field(alias="interpretationNumber", description="DEPRECATED and not populated anymore."),
    ] = None
    """
    DEPRECATED and not populated anymore.
    """

    is_implicit: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isImplicit"),
        pydantic.Field(
            alias="isImplicit",
            description='True if the entity is mentioned implicitly. Note that a mention can be implicit *and* have a non-empty range, for example if the entity is Sports, and this is inferred from the mention of "gym".',
        ),
    ] = None
    """
    True if the entity is mentioned implicitly. Note that a mention can be implicit *and* have a non-empty range, for example if the entity is Sports, and this is inferred from the mention of "gym".
    """

    lexical_annotation: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefLexicalAnnotation],
        FieldMetadata(alias="lexicalAnnotation"),
        pydantic.Field(
            alias="lexicalAnnotation",
            description="Provides a Wordgraph lexical signals for the mentioned range so it can be use in LooseParsing. Please don't use this field before consulting wordgraph-team.",
        ),
    ] = None
    """
    Provides a Wordgraph lexical signals for the mentioned range so it can be use in LooseParsing. Please don't use this field before consulting wordgraph-team.
    """

    low_confidence: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="lowConfidence"),
        pydantic.Field(
            alias="lowConfidence",
            description="Qref & Postref only: Set to true for candidates part of qref candidate output for which there was no mention in qref. Internal to qref and LooseParsing. Do not use outside of these systems.",
        ),
    ] = None
    """
    Qref & Postref only: Set to true for candidates part of qref candidate output for which there was no mention in qref. Internal to qref and LooseParsing. Do not use outside of these systems.
    """

    matching_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="matchingText"),
        pydantic.Field(
            alias="matchingText",
            description="Refcon-only: Annotated span in Refcon-normalized textual format, corresponding to the [begin end) offset interval in the CDoc. It will only be populated for CDocs originated from Docjoin extraction.",
        ),
    ] = None
    """
    Refcon-only: Annotated span in Refcon-normalized textual format, corresponding to the [begin end) offset interval in the CDoc. It will only be populated for CDocs originated from Docjoin extraction.
    """

    name_metadata: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefConceptNameMetadata],
        FieldMetadata(alias="nameMetadata"),
        pydantic.Field(alias="nameMetadata", description="Metadata attached to the name."),
    ] = None
    """
    Metadata attached to the name.
    """

    per_mention_lightweight_token: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefLightweightTokensPerMentionLightweightToken],
        FieldMetadata(alias="perMentionLightweightToken"),
        pydantic.Field(
            alias="perMentionLightweightToken",
            description="Provides concised access to all matched MatchedLightweightToken.",
        ),
    ] = None
    """
    Provides concised access to all matched MatchedLightweightToken.
    """

    personalization_context_outputs: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefPersonalizationContextOutputs],
        FieldMetadata(alias="personalizationContextOutputs"),
        pydantic.Field(
            alias="personalizationContextOutputs",
            description="Additional personalization output scores about this mention.",
        ),
    ] = None
    """
    Additional personalization output scores about this mention.
    """

    prior_probability: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="priorProbability"),
        pydantic.Field(alias="priorProbability", description="The prior probability of the entity for this mention."),
    ] = None
    """
    The prior probability of the entity for this mention.
    """

    reference_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="referenceScore"),
        pydantic.Field(
            alias="referenceScore",
            description="Whether the mention is a reference (e.g. it could be resolved to an entity coming from personal data) or not, currently only used for personal resolutions. Scores from 0 (not a reference) to 1 (reference). Use at your own risk as they are subject to change, advised to talk to refx-personal first.",
        ),
    ] = None
    """
    Whether the mention is a reference (e.g. it could be resolved to an entity coming from personal data) or not, currently only used for personal resolutions. Scores from 0 (not a reference) to 1 (reference). Use at your own risk as they are subject to change, advised to talk to refx-personal first.
    """

    resolution_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="resolutionScore"),
        pydantic.Field(
            alias="resolutionScore",
            description="Whether the mention is a resolution or not, currently only used for personal resolutions. Scores from 0 (not a resolution) to 1 (resolution). Use at your own risk as they are subject to change, advised to talk to refx-personal first.",
        ),
    ] = None
    """
    Whether the mention is a resolution or not, currently only used for personal resolutions. Scores from 0 (not a resolution) to 1 (resolution). Use at your own risk as they are subject to change, advised to talk to refx-personal first.
    """

    stuff: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Assorted things that can be added to a Mention.
    """

    subsegment_index: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefSubSegmentIndex],
        FieldMetadata(alias="subsegmentIndex"),
        pydantic.Field(
            alias="subsegmentIndex",
            description="Identifies the sub-segment where the annotation occurs. See SubSegmentIndex for details. Not present in QRef, also deprecated for URL segment types.",
        ),
    ] = None
    """
    Identifies the sub-segment where the annotation occurs. See SubSegmentIndex for details. Not present in QRef, also deprecated for URL segment types.
    """

    trusted_name_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="trustedNameConfidence"),
        pydantic.Field(
            alias="trustedNameConfidence",
            description="Confidence that this name is a trusted name of the entity. This is set only in case the confidence is higher than an internal threshold (see ConceptProbability).",
        ),
    ] = None
    """
    Confidence that this name is a trusted name of the entity. This is set only in case the confidence is higher than an internal threshold (see ConceptProbability).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

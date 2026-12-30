

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_caption_entity_doc_info import VideoContentSearchCaptionEntityDocInfo


class VideoContentSearchCaptionEntityAnchorFeatures(UniversalBaseModel):
    """
    Features and debug info for individual caption entity video anchors.
    """

    asr_mention_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="asrMentionText"),
        pydantic.Field(
            alias="asrMentionText",
            description="If the description anchor has been recognized as an entity and that entity has also been mention in the ASR, this is the mention text from the ASR.",
        ),
    ] = None
    """
    If the description anchor has been recognized as an entity and that entity has also been mention in the ASR, this is the mention text from the ASR.
    """

    asr_mention_transcript_offset: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="asrMentionTranscriptOffset"),
        pydantic.Field(
            alias="asrMentionTranscriptOffset",
            description="The start index of the ASR entity mention from the beginning of the ASR transcript. The index is included so that individual mentions that share the same mid and time can be distinguished which happens when an entity is mentioned multiple times in an ASR sentence. Each mid/asr_mention_transcript_offset will be unique.",
        ),
    ] = None
    """
    The start index of the ASR entity mention from the beginning of the ASR transcript. The index is included so that individual mentions that share the same mid and time can be distinguished which happens when an entity is mentioned multiple times in an ASR sentence. Each mid/asr_mention_transcript_offset will be unique.
    """

    asr_sentence: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="asrSentence"),
        pydantic.Field(alias="asrSentence", description="The nearest ASR sentence."),
    ] = None
    """
    The nearest ASR sentence.
    """

    asr_start_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="asrStartTime"),
        pydantic.Field(alias="asrStartTime", description="The begin time in ms of the ASR sentence."),
    ] = None
    """
    The begin time in ms of the ASR sentence.
    """

    bert_scores: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="bertScores"),
        pydantic.Field(
            alias="bertScores",
            description="The result of the BERT inference using the title, ASR sentence and entity mention text.",
        ),
    ] = None
    """
    The result of the BERT inference using the title, ASR sentence and entity mention text.
    """

    broadness: typing.Optional[float] = pydantic.Field(default=None)
    """
    A score to help determine how specific this entity is.
    """

    duration_coverage: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="durationCoverage"),
        pydantic.Field(
            alias="durationCoverage",
            description="The percentage of the video covered by the span of the first mention to the last mention.",
        ),
    ] = None
    """
    The percentage of the video covered by the span of the first mention to the last mention.
    """

    entity_connectedness: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="entityConnectedness"),
        pydantic.Field(alias="entityConnectedness", description="The webref connectedness score of the entity."),
    ] = None
    """
    The webref connectedness score of the entity.
    """

    entity_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="entityDescription"),
        pydantic.Field(alias="entityDescription", description="A short text describing the entity."),
    ] = None
    """
    A short text describing the entity.
    """

    entity_info: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchCaptionEntityDocInfo],
        FieldMetadata(alias="entityInfo"),
        pydantic.Field(
            alias="entityInfo",
            description="Information about how many documents the entity occurred in and how many total mentions the entity has across the entire video corpus.",
        ),
    ] = None
    """
    Information about how many documents the entity occurred in and how many total mentions the entity has across the entire video corpus.
    """

    entity_mention_in_description: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="entityMentionInDescription"),
        pydantic.Field(
            alias="entityMentionInDescription",
            description="Whether or not the entity mention text appears in the description of the video.",
        ),
    ] = None
    """
    Whether or not the entity mention text appears in the description of the video.
    """

    estimated_mention_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="estimatedMentionTime"),
        pydantic.Field(
            alias="estimatedMentionTime",
            description="The estimated begin time in ms of the entity mention using the text offset divided by the ASR duration.",
        ),
    ] = None
    """
    The estimated begin time in ms of the entity mention using the text offset divided by the ASR duration.
    """

    group_cohesion: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="groupCohesion"),
        pydantic.Field(
            alias="groupCohesion", description="Average similarity between this anchor and other anchors in the set."
        ),
    ] = None
    """
    Average similarity between this anchor and other anchors in the set.
    """

    hypernym_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="hypernymConfidence"),
        pydantic.Field(alias="hypernymConfidence", description="The confidence of the hypernym used as the set label."),
    ] = None
    """
    The confidence of the hypernym used as the set label.
    """

    hypernym_count: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="hypernymCount"),
        pydantic.Field(alias="hypernymCount", description="Number of hypernyms used for calculating similarity."),
    ] = None
    """
    Number of hypernyms used for calculating similarity.
    """

    hyperpedia_salient_terms_similarity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="hyperpediaSalientTermsSimilarity"),
        pydantic.Field(
            alias="hyperpediaSalientTermsSimilarity",
            description="The cosine similarity between the document salient terms and the hyperpedia hypernyms for a given entity.",
        ),
    ] = None
    """
    The cosine similarity between the document salient terms and the hyperpedia hypernyms for a given entity.
    """

    in_webref_entities: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inWebrefEntities"),
        pydantic.Field(alias="inWebrefEntities", description="Whether or not this entity is in the webref entities."),
    ] = None
    """
    Whether or not this entity is in the webref entities.
    """

    is_oracle_entity: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isOracleEntity"),
        pydantic.Field(
            alias="isOracleEntity", description="True if the given entity appears as an Oracle followup query."
        ),
    ] = None
    """
    True if the given entity appears as an Oracle followup query.
    """

    is_product: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isProduct"),
        pydantic.Field(
            alias="isProduct",
            description="Whether this entity counts as a 'product' for the purpose of dividing entities between the 'related topics' and 'products in this video' features.",
        ),
    ] = None
    """
    Whether this entity counts as a 'product' for the purpose of dividing entities between the 'related topics' and 'products in this video' features.
    """

    max_mention_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxMentionConfidence"),
        pydantic.Field(
            alias="maxMentionConfidence",
            description="The maximum confidence of all of the entity mentions in the transcript.",
        ),
    ] = None
    """
    The maximum confidence of all of the entity mentions in the transcript.
    """

    mention_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="mentionConfidence"),
        pydantic.Field(
            alias="mentionConfidence", description="The confidence that the ASR mention matches the given mid."
        ),
    ] = None
    """
    The confidence that the ASR mention matches the given mid.
    """

    mentions: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of times an entity is mentioned in the ASR transcript.
    """

    ms_from_last_anchor: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="msFromLastAnchor"),
        pydantic.Field(
            alias="msFromLastAnchor",
            description="The duration in ms between this anchor and the previous anchor or the beginning of the video if this is the first anchor.",
        ),
    ] = None
    """
    The duration in ms between this anchor and the previous anchor or the beginning of the video if this is the first anchor.
    """

    next_asr_sentence: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextAsrSentence"),
        pydantic.Field(
            alias="nextAsrSentence", description='The ASR sentence after asr_sentence or "" if it is the last sentence.'
        ),
    ] = None
    """
    The ASR sentence after asr_sentence or "" if it is the last sentence.
    """

    other_asr_mention_text: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="otherAsrMentionText"),
        pydantic.Field(alias="otherAsrMentionText", description="The ASR text of each mention of the entity."),
    ] = None
    """
    The ASR text of each mention of the entity.
    """

    other_estimated_mention_times: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="otherEstimatedMentionTimes"),
        pydantic.Field(alias="otherEstimatedMentionTimes", description="Each time the entity was mentioned."),
    ] = None
    """
    Each time the entity was mentioned.
    """

    previous_asr_sentence: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="previousAsrSentence"),
        pydantic.Field(
            alias="previousAsrSentence",
            description='The ASR sentence before asr_sentence or "" if it is the first sentence.',
        ),
    ] = None
    """
    The ASR sentence before asr_sentence or "" if it is the first sentence.
    """

    trusted_name_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="trustedNameConfidence"),
        pydantic.Field(
            alias="trustedNameConfidence", description="The confidence that the ASR mention is a trusted name."
        ),
    ] = None
    """
    The confidence that the ASR mention is a trusted name.
    """

    webref_entity_topicality: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="webrefEntityTopicality"),
        pydantic.Field(
            alias="webrefEntityTopicality",
            description="The webref entity topicality score if the entity is a webref entity and 0 if not.",
        ),
    ] = None
    """
    The webref entity topicality score if the entity is a webref entity and 0 if not.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

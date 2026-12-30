

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_aspect import VideoContentSearchAspect


class VideoContentSearchShoppingOpinionsAnchorFeatures(UniversalBaseModel):
    """
    Features for an individual Shopping Opinions Anchor. This file is used for video anchor use case. Next Id: 34
    """

    anchor_label: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="anchorLabel"),
        pydantic.Field(alias="anchorLabel", description="The anchor label."),
    ] = None
    """
    The anchor label.
    """

    anchor_label_first_mention_pos: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="anchorLabelFirstMentionPos"),
        pydantic.Field(
            alias="anchorLabelFirstMentionPos",
            description="The first anchor_label mention position (word index, 0-based). It is computed from the snippet_sub_segment if exists. Otherwise it is computed from the snippet. It is not populated if there is no such mention.",
        ),
    ] = None
    """
    The first anchor_label mention position (word index, 0-based). It is computed from the snippet_sub_segment if exists. Otherwise it is computed from the snippet. It is not populated if there is no such mention.
    """

    anchor_label_sentiment: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="anchorLabelSentiment"),
        pydantic.Field(
            alias="anchorLabelSentiment",
            description='The sentiment score of the anchor label, with range: [-1, 1]. If using Lumin Pro/Con tags as the anchor labels, the "Pro" Lumin tag will have a score of 1 and Con Lumin tag will have a score of -1.',
        ),
    ] = None
    """
    The sentiment score of the anchor label, with range: [-1, 1]. If using Lumin Pro/Con tags as the anchor labels, the "Pro" Lumin tag will have a score of 1 and Con Lumin tag will have a score of -1.
    """

    anchor_label_words_mentions: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="anchorLabelWordsMentions"),
        pydantic.Field(
            alias="anchorLabelWordsMentions",
            description="The number of times words in anchor label (that is not a stopword) being mentioned in the snippet.",
        ),
    ] = None
    """
    The number of times words in anchor label (that is not a stopword) being mentioned in the snippet.
    """

    anchor_or_aspect_first_mention_pos: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="anchorOrAspectFirstMentionPos"),
        pydantic.Field(
            alias="anchorOrAspectFirstMentionPos",
            description="The smaller number of anchor_label_first_mention_pos and lumin_aspect_first_mention_pos.",
        ),
    ] = None
    """
    The smaller number of anchor_label_first_mention_pos and lumin_aspect_first_mention_pos.
    """

    anchor_or_aspect_words_mentions: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="anchorOrAspectWordsMentions"),
        pydantic.Field(
            alias="anchorOrAspectWordsMentions",
            description="The number of times words in anchor label or Lumin aspect (that is not a stopword) being mentioned in the snippet. If a word exists in both anchor label and Lumin aspect, it shall be only counted once for a mention in the snippet.",
        ),
    ] = None
    """
    The number of times words in anchor label or Lumin aspect (that is not a stopword) being mentioned in the snippet. If a word exists in both anchor label and Lumin aspect, it shall be only counted once for a mention in the snippet.
    """

    aspect: typing.Optional[VideoContentSearchAspect] = pydantic.Field(default=None)
    """
    Product aspect being discussed by this Shopping Opinions.
    """

    asr_for_pro_con_extraction: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="asrForProConExtraction"),
        pydantic.Field(
            alias="asrForProConExtraction",
            description="The asr with sentence break that was used for pro/con extraction.",
        ),
    ] = None
    """
    The asr with sentence break that was used for pro/con extraction.
    """

    babel_similarity_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="babelSimilarityScore"),
        pydantic.Field(
            alias="babelSimilarityScore",
            description="The Babel similarity score between the snippet and the anchor label.",
        ),
    ] = None
    """
    The Babel similarity score between the snippet and the anchor label.
    """

    con_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="conScore"),
        pydantic.Field(alias="conScore", description="The classification score of the anchor being a con opinion."),
    ] = None
    """
    The classification score of the anchor being a con opinion.
    """

    grampus_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="grampusScore"),
        pydantic.Field(
            alias="grampusScore", description="The score from the Grampus model if the pro/con is extracted by Grampus."
        ),
    ] = None
    """
    The score from the Grampus model if the pro/con is extracted by Grampus.
    """

    is_con: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isCon"),
        pydantic.Field(alias="isCon", description="Whether the anchor is classified as a con opinion."),
    ] = None
    """
    Whether the anchor is classified as a con opinion.
    """

    is_pro: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPro"),
        pydantic.Field(alias="isPro", description="Whether the anchor is classified as a pro opinion."),
    ] = None
    """
    Whether the anchor is classified as a pro opinion.
    """

    is_pro_con_when_extracted_from_mum: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isProConWhenExtractedFromMum"),
        pydantic.Field(
            alias="isProConWhenExtractedFromMum",
            description="True if the anchor is considered as pro or con when extracted from MUM.",
        ),
    ] = None
    """
    True if the anchor is considered as pro or con when extracted from MUM.
    """

    lumin_aspect: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="luminAspect"),
        pydantic.Field(alias="luminAspect", description='The lumin aspect of the Pro/Con Lumin tag. e.g. "weight".'),
    ] = None
    """
    The lumin aspect of the Pro/Con Lumin tag. e.g. "weight".
    """

    lumin_aspect_first_mention_pos: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="luminAspectFirstMentionPos"),
        pydantic.Field(
            alias="luminAspectFirstMentionPos",
            description="The first Lumin aspect mention position (word index, 0-based). It is computed from the snippet_sub_segment if exists. Otherwise it is computed from the snippet. It is not populated if there is no such mention.",
        ),
    ] = None
    """
    The first Lumin aspect mention position (word index, 0-based). It is computed from the snippet_sub_segment if exists. Otherwise it is computed from the snippet. It is not populated if there is no such mention.
    """

    lumin_aspect_words_mentions: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="luminAspectWordsMentions"),
        pydantic.Field(
            alias="luminAspectWordsMentions",
            description="The number of times words in Lumin aspect (that is not a stopword) being mentioned in the snippet.",
        ),
    ] = None
    """
    The number of times words in Lumin aspect (that is not a stopword) being mentioned in the snippet.
    """

    lumin_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="luminScore"),
        pydantic.Field(
            alias="luminScore", description="The Lumin model score for the anchor label against the segment."
        ),
    ] = None
    """
    The Lumin model score for the anchor label against the segment.
    """

    mum_product_aspect: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mumProductAspect"),
        pydantic.Field(
            alias="mumProductAspect", description="The product aspect of the pro/con generated using the MUM model."
        ),
    ] = None
    """
    The product aspect of the pro/con generated using the MUM model.
    """

    mum_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="mumScore"),
        pydantic.Field(
            alias="mumScore", description="The score from the MUM model if the pro/con anchor is extracted by MUM."
        ),
    ] = None
    """
    The score from the MUM model if the pro/con anchor is extracted by MUM.
    """

    opinions_dolphin_descriptiveness_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="opinionsDolphinDescriptivenessScore"),
        pydantic.Field(
            alias="opinionsDolphinDescriptivenessScore",
            description="Scores from Opinions Dolphin scorer. Opinions Dolphin scorer is built by finetuning the Dolphin-based Video Anchor Unified Scorer V2 on the Opinions anchors ratings. It outputs two scores, which are optimized for descriptiveness and usefulness ratings respectively. 'descriptiveness_score' measures how well the anchor label describes the video section. 'usefulness_score' measures how useful the anchor label is for jumping to an important section in the video. go/vs-opinions-migration-report",
        ),
    ] = None
    """
    Scores from Opinions Dolphin scorer. Opinions Dolphin scorer is built by finetuning the Dolphin-based Video Anchor Unified Scorer V2 on the Opinions anchors ratings. It outputs two scores, which are optimized for descriptiveness and usefulness ratings respectively. 'descriptiveness_score' measures how well the anchor label describes the video section. 'usefulness_score' measures how useful the anchor label is for jumping to an important section in the video. go/vs-opinions-migration-report
    """

    opinions_dolphin_usefulness_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="opinionsDolphinUsefulnessScore"),
        pydantic.Field(alias="opinionsDolphinUsefulnessScore"),
    ] = None
    pro_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="proScore"),
        pydantic.Field(alias="proScore", description="The classification score of the anchor being a pro opinion."),
    ] = None
    """
    The classification score of the anchor being a pro opinion.
    """

    product_name_from_title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="productNameFromTitle"),
        pydantic.Field(
            alias="productNameFromTitle", description="The product name from title extracted by the grampus model."
        ),
    ] = None
    """
    The product name from title extracted by the grampus model.
    """

    question: typing.Optional[str] = pydantic.Field(default=None)
    """
    The question used to score this video segment.
    """

    snippet: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ASR for the selected segment window.
    """

    snippet_qa_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="snippetQaScore"),
        pydantic.Field(
            alias="snippetQaScore",
            description="The QA model score for the selected segment window against the question.",
        ),
    ] = None
    """
    The QA model score for the selected segment window against the question.
    """

    snippet_sentiment_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="snippetSentimentScore"),
        pydantic.Field(
            alias="snippetSentimentScore",
            description="The go/scarlett sentiment score of the selected segment window. Positive score represents positive sentiment. Negative score represents negative sentiment.",
        ),
    ] = None
    """
    The go/scarlett sentiment score of the selected segment window. Positive score represents positive sentiment. Negative score represents negative sentiment.
    """

    snippet_sub_segment: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="snippetSubSegment"),
        pydantic.Field(
            alias="snippetSubSegment",
            description="The ASR for the best matched sub segment inside the selected segment.",
        ),
    ] = None
    """
    The ASR for the best matched sub segment inside the selected segment.
    """

    snippet_sub_segment_qa_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="snippetSubSegmentQaScore"),
        pydantic.Field(
            alias="snippetSubSegmentQaScore",
            description="The QA model score for the best sub segment against the question.",
        ),
    ] = None
    """
    The QA model score for the best sub segment against the question.
    """

    snippet_sub_segment_sentiment_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="snippetSubSegmentSentimentScore"),
        pydantic.Field(
            alias="snippetSubSegmentSentimentScore",
            description="The go/scarlett sentiment score of the best matched sub segment. Positive score represents positive sentiment. Negative score represents negative sentiment.",
        ),
    ] = None
    """
    The go/scarlett sentiment score of the best matched sub segment. Positive score represents positive sentiment. Negative score represents negative sentiment.
    """

    snippet_sub_segment_word_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="snippetSubSegmentWordCount"),
        pydantic.Field(
            alias="snippetSubSegmentWordCount",
            description="The number of words in the ASR for the best matched sub segment.",
        ),
    ] = None
    """
    The number of words in the ASR for the best matched sub segment.
    """

    snippet_word_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="snippetWordCount"),
        pydantic.Field(
            alias="snippetWordCount", description="The number of words in the ASR for the selected segment window."
        ),
    ] = None
    """
    The number of words in the ASR for the selected segment window.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

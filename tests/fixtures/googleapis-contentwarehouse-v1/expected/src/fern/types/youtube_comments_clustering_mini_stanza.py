

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .apps_people_activity_streamquality_distiller_engagements import (
    AppsPeopleActivityStreamqualityDistillerEngagements,
)
from .security_credentials_principal_proto import SecurityCredentialsPrincipalProto
from .social_common_segments import SocialCommonSegments
from .social_stanza_stanza_restriction import SocialStanzaStanzaRestriction
from .video_youtube_comments_classification_proto_you_tube_comment_smart_reply import (
    VideoYoutubeCommentsClassificationProtoYouTubeCommentSmartReply,
)
from .video_youtube_comments_ranking_ctr_metrics import VideoYoutubeCommentsRankingCtrMetrics
from .youtube_backstage_super_vod_comment_info import YoutubeBackstageSuperVodCommentInfo
from .youtube_comments_api_comment_moderated_restriction import YoutubeCommentsApiCommentModeratedRestriction
from .youtube_comments_clustering_mini_stanza_comment_type import YoutubeCommentsClusteringMiniStanzaCommentType
from .youtube_comments_clustering_mini_stanza_creation_device import YoutubeCommentsClusteringMiniStanzaCreationDevice
from .youtube_comments_ranking_you_tube_comment_text_embedding import YoutubeCommentsRankingYouTubeCommentTextEmbedding
from .youtube_comments_ranking_you_tube_comment_text_quality_annotation import (
    YoutubeCommentsRankingYouTubeCommentTextQualityAnnotation,
)
from .youtube_comments_sentiment_sentiment import YoutubeCommentsSentimentSentiment
from .youtube_distiller_blarney_stone_scores import YoutubeDistillerBlarneyStoneScores


class YoutubeCommentsClusteringMiniStanza(UniversalBaseModel):
    """
    Intended to be simpler to work with than the ExportedStanza it's derived from See documentation: https://g3doc.corp.google.com/company/teams/youtube/community_intelligence/eng_resources/data_sources.md#ministanza Next available: 80
    """

    ansible_scores: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, float]],
        FieldMetadata(alias="ansibleScores"),
        pydantic.Field(alias="ansibleScores", description="TnS Ansible scores map. Keyed by various model names."),
    ] = None
    """
    TnS Ansible scores map. Keyed by various model names.
    """

    automod_scores: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, float]],
        FieldMetadata(alias="automodScores"),
        pydantic.Field(alias="automodScores", description="Automod scores map. Keyed by various model names."),
    ] = None
    """
    Automod scores map. Keyed by various model names.
    """

    blarney_stone_score: typing_extensions.Annotated[
        typing.Optional[YoutubeDistillerBlarneyStoneScores],
        FieldMetadata(alias="blarneyStoneScore"),
        pydantic.Field(alias="blarneyStoneScore", description="The blarney stone score."),
    ] = None
    """
    The blarney stone score.
    """

    channel_discussion_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="channelDiscussionId"),
        pydantic.Field(
            alias="channelDiscussionId",
            description="The channel this channel discussion comment belongs to. Note that this will match channel_id for such comments.",
        ),
    ] = None
    """
    The channel this channel discussion comment belongs to. Note that this will match channel_id for such comments.
    """

    channel_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="channelId"),
        pydantic.Field(alias="channelId", description="The channel of the video this comment belongs to."),
    ] = None
    """
    The channel of the video this comment belongs to.
    """

    channel_profile_quality_scores: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, float]],
        FieldMetadata(alias="channelProfileQualityScores"),
        pydantic.Field(
            alias="channelProfileQualityScores",
            description="Channel profile quality scores map. Keyed by various model names.",
        ),
    ] = None
    """
    Channel profile quality scores map. Keyed by various model names.
    """

    char_entropy: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="charEntropy"),
        pydantic.Field(alias="charEntropy", description="Char entropy of the comment."),
    ] = None
    """
    Char entropy of the comment.
    """

    comment_classification: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, float]],
        FieldMetadata(alias="commentClassification"),
        pydantic.Field(
            alias="commentClassification",
            description='Comment classification mapping all secondary keys to values. E.g. {"joke_v1":0.8, "joke_v2":0.7, "question_v1":0.3}.',
        ),
    ] = None
    """
    Comment classification mapping all secondary keys to values. E.g. {"joke_v1":0.8, "joke_v2":0.7, "question_v1":0.3}.
    """

    comment_classification_buckets: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="commentClassificationBuckets"),
        pydantic.Field(
            alias="commentClassificationBuckets",
            description="List of pre-defined classification score buckets to which the comment belongs. E.g. satisfaction_v1_percentile_80.",
        ),
    ] = None
    """
    List of pre-defined classification score buckets to which the comment belongs. E.g. satisfaction_v1_percentile_80.
    """

    comment_classification_ranking: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, float]],
        FieldMetadata(alias="commentClassificationRanking"),
        pydantic.Field(
            alias="commentClassificationRanking",
            description='Comment classification for ranking mapping all secondary keys to values. E.g. {"joke_v1":0.8, "joke_v2":0.7, "question_v1":0.3}.',
        ),
    ] = None
    """
    Comment classification for ranking mapping all secondary keys to values. E.g. {"joke_v1":0.8, "joke_v2":0.7, "question_v1":0.3}.
    """

    comment_moderated_restrictions: typing_extensions.Annotated[
        typing.Optional[typing.List[YoutubeCommentsApiCommentModeratedRestriction]],
        FieldMetadata(alias="commentModeratedRestrictions"),
        pydantic.Field(
            alias="commentModeratedRestrictions",
            description="Contains various comment moderated restrictions. Only available in the Atlas version. Extracted from http://shortn/_2LzgPEF5K3",
        ),
    ] = None
    """
    Contains various comment moderated restrictions. Only available in the Atlas version. Extracted from http://shortn/_2LzgPEF5K3
    """

    comment_type: typing_extensions.Annotated[
        typing.Optional[YoutubeCommentsClusteringMiniStanzaCommentType],
        FieldMetadata(alias="commentType"),
        pydantic.Field(alias="commentType", description="Whether the comment is on a video, post, or other product."),
    ] = None
    """
    Whether the comment is on a video, post, or other product.
    """

    content: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text content of the comment.
    """

    content_update_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentUpdateTimestamp"),
        pydantic.Field(
            alias="contentUpdateTimestamp",
            description="The stanza content last update timestamp, as observed by the server. Note that for many comments older than Nov. 2014 this is unset in the original stanza. MiniStanza tries to be consistent with the original so for such comments it remains unset in MiniStanza. If you use this field you should check has_content_update_timestamp().",
        ),
    ] = None
    """
    The stanza content last update timestamp, as observed by the server. Note that for many comments older than Nov. 2014 this is unset in the original stanza. MiniStanza tries to be consistent with the original so for such comments it remains unset in MiniStanza. If you use this field you should check has_content_update_timestamp().
    """

    coverage_sampling_eligible: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="coverageSamplingEligible"),
        pydantic.Field(
            alias="coverageSamplingEligible",
            description="Whether or not this comment is eligible for comment classifier coverage sampling (in Kapla). Refer to go/coverage-monitoring-for-kapla-comment-classifiers for more information.",
        ),
    ] = None
    """
    Whether or not this comment is eligible for comment classifier coverage sampling (in Kapla). Refer to go/coverage-monitoring-for-kapla-comment-classifiers for more information.
    """

    creation_device: typing_extensions.Annotated[
        typing.Optional[YoutubeCommentsClusteringMiniStanzaCreationDevice],
        FieldMetadata(alias="creationDevice"),
        pydantic.Field(
            alias="creationDevice", description="The creation device. Derived from shares:yt_creation_device"
        ),
    ] = None
    """
    The creation device. Derived from shares:yt_creation_device
    """

    creation_time_in_seconds: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="creationTimeInSeconds"),
        pydantic.Field(alias="creationTimeInSeconds", description="The time when the comment is created."),
    ] = None
    """
    The time when the comment is created.
    """

    detailed_language_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="detailedLanguageCode"),
        pydantic.Field(
            alias="detailedLanguageCode",
            description="The language code with extra script details. This is derived from detailed_language_code if it's populated, otherwise the same as language_code. E.g. mr-Latn",
        ),
    ] = None
    """
    The language code with extra script details. This is derived from detailed_language_code if it's populated, otherwise the same as language_code. E.g. mr-Latn
    """

    distiller_engagements: typing_extensions.Annotated[
        typing.Optional[AppsPeopleActivityStreamqualityDistillerEngagements],
        FieldMetadata(alias="distillerEngagements"),
        pydantic.Field(
            alias="distillerEngagements", description="All distiller engagements like reports and downvotes."
        ),
    ] = None
    """
    All distiller engagements like reports and downvotes.
    """

    eligible_qualified_teaser_filters: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="eligibleQualifiedTeaserFilters"),
        pydantic.Field(
            alias="eligibleQualifiedTeaserFilters",
            description="The qualified comment teaser filters that this comment is eligible for. Refer to go/comment-teaser-design for more information.",
        ),
    ] = None
    """
    The qualified comment teaser filters that this comment is eligible for. Refer to go/comment-teaser-design for more information.
    """

    empirical_ctrs: typing_extensions.Annotated[
        typing.Optional[VideoYoutubeCommentsRankingCtrMetrics],
        FieldMetadata(alias="empiricalCtrs"),
        pydantic.Field(alias="empiricalCtrs", description="Comments empirical CTRs."),
    ] = None
    """
    Comments empirical CTRs.
    """

    fds: typing.Optional[float] = pydantic.Field(default=None)
    """
    Fountain Discovery Score, which represents the reputation of the author.
    """

    has_creator_heart: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasCreatorHeart"),
        pydantic.Field(
            alias="hasCreatorHeart", description="Indicator for whether there is creator heart on this comment."
        ),
    ] = None
    """
    Indicator for whether there is creator heart on this comment.
    """

    has_creator_reply: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasCreatorReply"),
        pydantic.Field(alias="hasCreatorReply", description="If the comment has a creator reply."),
    ] = None
    """
    If the comment has a creator reply.
    """

    impersonation_scores: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, float]],
        FieldMetadata(alias="impersonationScores"),
        pydantic.Field(
            alias="impersonationScores", description="Impersonation scores map. Keyed by secondary key (score type)."
        ),
    ] = None
    """
    Impersonation scores map. Keyed by secondary key (score type).
    """

    is_author_sponsor: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isAuthorSponsor"),
        pydantic.Field(alias="isAuthorSponsor", description="If the author is a channel member (sponsor)."),
    ] = None
    """
    If the author is a channel member (sponsor).
    """

    is_deleted: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDeleted"),
        pydantic.Field(
            alias="isDeleted",
            description="Whether a comment is from deleted shares. See stanza_restrictions for more specific information and is_publicly_visible for comments which are allowed to be seen by everyone.",
        ),
    ] = None
    """
    Whether a comment is from deleted shares. See stanza_restrictions for more specific information and is_publicly_visible for comments which are allowed to be seen by everyone.
    """

    is_pinned: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPinned"),
        pydantic.Field(
            alias="isPinned",
            description="Whether the comment is pinned. This is derived from the DestinationStreamDump.",
        ),
    ] = None
    """
    Whether the comment is pinned. This is derived from the DestinationStreamDump.
    """

    is_publicly_visible: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPubliclyVisible"),
        pydantic.Field(alias="isPubliclyVisible", description="If the post is publicly visible."),
    ] = None
    """
    If the post is publicly visible.
    """

    is_reply: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isReply"),
        pydantic.Field(alias="isReply", description="Whether the comment is a reply."),
    ] = None
    """
    Whether the comment is a reply.
    """

    is_subscriber: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSubscriber"),
        pydantic.Field(
            alias="isSubscriber", description="If the comment author is publicly subscribed to the channel."
        ),
    ] = None
    """
    If the comment author is publicly subscribed to the channel.
    """

    language_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="languageCode"),
        pydantic.Field(
            alias="languageCode",
            description="Unicode CLDR language code of the segments, as implemented by //depot/google3/java/com/google/i18n/identifiers/LanguageCode.java This is derived from user_content and should be considered the canonical language code of the comment.",
        ),
    ] = None
    """
    Unicode CLDR language code of the segments, as implemented by //depot/google3/java/com/google/i18n/identifiers/LanguageCode.java This is derived from user_content and should be considered the canonical language code of the comment.
    """

    last_reply_timestamp_usec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastReplyTimestampUsec"),
        pydantic.Field(alias="lastReplyTimestampUsec", description="The time when last reply is created."),
    ] = None
    """
    The time when last reply is created.
    """

    low_quality_decisions: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, bool]],
        FieldMetadata(alias="lowQualityDecisions"),
        pydantic.Field(
            alias="lowQualityDecisions",
            description="Low quality decisions. Keyed by decision types corresponding to secondary keys.",
        ),
    ] = None
    """
    Low quality decisions. Keyed by decision types corresponding to secondary keys.
    """

    low_quality_scores: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, float]],
        FieldMetadata(alias="lowQualityScores"),
        pydantic.Field(
            alias="lowQualityScores",
            description="Comment low quality scores. Keyed by various model names. Rename from the old automod_scores.",
        ),
    ] = None
    """
    Comment low quality scores. Keyed by various model names. Rename from the old automod_scores.
    """

    mentioned_timestamp_comment_second: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="mentionedTimestampCommentSecond"),
        pydantic.Field(
            alias="mentionedTimestampCommentSecond", description='Timed comments for the "mentioned" secondary key.'
        ),
    ] = None
    """
    Timed comments for the "mentioned" secondary key.
    """

    misinfo_scores: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, float]],
        FieldMetadata(alias="misinfoScores"),
        pydantic.Field(alias="misinfoScores", description="Misinfo scores map. Keyed by various model names."),
    ] = None
    """
    Misinfo scores map. Keyed by various model names.
    """

    num_dislikes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numDislikes"),
        pydantic.Field(alias="numDislikes", description="Number of dislikes the comment has."),
    ] = None
    """
    Number of dislikes the comment has.
    """

    num_likes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numLikes"),
        pydantic.Field(alias="numLikes", description="Number of likes the comment has."),
    ] = None
    """
    Number of likes the comment has.
    """

    num_repliers: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numRepliers"),
        pydantic.Field(alias="numRepliers", description="Number of different repliers the comment has."),
    ] = None
    """
    Number of different repliers the comment has.
    """

    num_replies: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numReplies"),
        pydantic.Field(alias="numReplies", description="Number of non-abusive replies the comment has."),
    ] = None
    """
    Number of non-abusive replies the comment has.
    """

    num_subscribers_bucket: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numSubscribersBucket"),
        pydantic.Field(
            alias="numSubscribersBucket", description="Bucketed number of subscribers held by comment author."
        ),
    ] = None
    """
    Bucketed number of subscribers held by comment author.
    """

    offline_engagement_scores: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, float]],
        FieldMetadata(alias="offlineEngagementScores"),
        pydantic.Field(
            alias="offlineEngagementScores", description="Offline engagement scores map. Keyed by various model names."
        ),
    ] = None
    """
    Offline engagement scores map. Keyed by various model names.
    """

    parent_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="parentId"),
        pydantic.Field(
            alias="parentId",
            description="The parent stanza's stanza_id, empty for top-level posts (non-replies). Prefer is_reply field for checking if a comment is a reply since that is unaffected by surrogatization. For replies to replies, this is the root stanza_id (not guaranteed AFAIK).",
        ),
    ] = None
    """
    The parent stanza's stanza_id, empty for top-level posts (non-replies). Prefer is_reply field for checking if a comment is a reply since that is unaffected by surrogatization. For replies to replies, this is the root stanza_id (not guaranteed AFAIK).
    """

    post_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="postId"),
        pydantic.Field(alias="postId", description="The post this comment belongs to."),
    ] = None
    """
    The post this comment belongs to.
    """

    ranking_post_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rankingPostLanguage"),
        pydantic.Field(
            alias="rankingPostLanguage",
            description="The language code stored in the KV pair ranking:post_language. This should usually be the same as language_code but is not guaranteed to be identical. The KV pair is needed because SBE ranking can't consume user_content. Still populated, but deprecated.",
        ),
    ] = None
    """
    The language code stored in the KV pair ranking:post_language. This should usually be the same as language_code but is not guaranteed to be identical. The KV pair is needed because SBE ranking can't consume user_content. Still populated, but deprecated.
    """

    segments: typing.Optional[SocialCommonSegments] = pydantic.Field(default=None)
    """
    A textual content for the context.
    """

    sensitivity_scores: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, float]],
        FieldMetadata(alias="sensitivityScores"),
        pydantic.Field(
            alias="sensitivityScores",
            description="Sensitivity scores map for smart reply sensitivity scores. Keyed by model names. See (g3doc/company/teams/expander/research/conversation/sensitive.md) for more information on sensitivity scores.",
        ),
    ] = None
    """
    Sensitivity scores map for smart reply sensitivity scores. Keyed by model names. See (g3doc/company/teams/expander/research/conversation/sensitive.md) for more information on sensitivity scores.
    """

    sentiment: typing.Optional[YoutubeCommentsSentimentSentiment] = pydantic.Field(default=None)
    """
    Sentiment. This omits entity_sentiment and keeps only the polarity, magnitude, and score. Sentiment as currently implemented is not debiased and has limited language coverage. Please read go/comments-sentiment-access before using.
    """

    short_reply_video_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="shortReplyVideoId"),
        pydantic.Field(
            alias="shortReplyVideoId",
            description="Associated Short Reply video ID if the comment represents a Short Reply. See go/yt-comment-sticker-m2.",
        ),
    ] = None
    """
    Associated Short Reply video ID if the comment represents a Short Reply. See go/yt-comment-sticker-m2.
    """

    smart_replies: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, VideoYoutubeCommentsClassificationProtoYouTubeCommentSmartReply]],
        FieldMetadata(alias="smartReplies"),
        pydantic.Field(alias="smartReplies", description="Smart replies for this comment. Keyed by model names."),
    ] = None
    """
    Smart replies for this comment. Keyed by model names.
    """

    stanza_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stanzaId"),
        pydantic.Field(alias="stanzaId", description="Refers to the stanza this data is derived from."),
    ] = None
    """
    Refers to the stanza this data is derived from.
    """

    stanza_restrictions: typing_extensions.Annotated[
        typing.Optional[typing.List[SocialStanzaStanzaRestriction]],
        FieldMetadata(alias="stanzaRestrictions"),
        pydantic.Field(
            alias="stanzaRestrictions", description="Contains various restriction information about a stanza."
        ),
    ] = None
    """
    Contains various restriction information about a stanza.
    """

    subject: typing.Optional[SecurityCredentialsPrincipalProto] = pydantic.Field(default=None)
    """
    The author of the comment
    """

    subject_is_video_owner: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="subjectIsVideoOwner"),
        pydantic.Field(alias="subjectIsVideoOwner", description="Whether the comment is authored by the creator."),
    ] = None
    """
    Whether the comment is authored by the creator.
    """

    subscription_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="subscriptionTimestamp"),
        pydantic.Field(
            alias="subscriptionTimestamp",
            description="The timestamp (in seconds) when the author subscribed to the channel.",
        ),
    ] = None
    """
    The timestamp (in seconds) when the author subscribed to the channel.
    """

    super_thanks_info: typing_extensions.Annotated[
        typing.Optional[YoutubeBackstageSuperVodCommentInfo],
        FieldMetadata(alias="superThanksInfo"),
        pydantic.Field(
            alias="superThanksInfo",
            description="Super Thanks related info if a comment is posted through a Super Thanks purchase.",
        ),
    ] = None
    """
    Super Thanks related info if a comment is posted through a Super Thanks purchase.
    """

    text_embedding: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, YoutubeCommentsRankingYouTubeCommentTextEmbedding]],
        FieldMetadata(alias="textEmbedding"),
        pydantic.Field(alias="textEmbedding", description="Comment text embedding."),
    ] = None
    """
    Comment text embedding.
    """

    text_length: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="textLength"),
        pydantic.Field(alias="textLength", description="Text length of the comment."),
    ] = None
    """
    Text length of the comment.
    """

    text_quality_scores: typing_extensions.Annotated[
        typing.Optional[YoutubeCommentsRankingYouTubeCommentTextQualityAnnotation],
        FieldMetadata(alias="textQualityScores"),
        pydantic.Field(
            alias="textQualityScores",
            description="Predicted probability of the comment being flagged based on the text.",
        ),
    ] = None
    """
    Predicted probability of the comment being flagged based on the text.
    """

    text_quality_scores2: typing_extensions.Annotated[
        typing.Optional[YoutubeCommentsRankingYouTubeCommentTextQualityAnnotation],
        FieldMetadata(alias="textQualityScores2"),
        pydantic.Field(
            alias="textQualityScores2",
            description="Predicted probability of the comment being flagged based on the text. For testing the new annotation process only.",
        ),
    ] = None
    """
    Predicted probability of the comment being flagged based on the text. For testing the new annotation process only.
    """

    video_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="videoId"),
        pydantic.Field(alias="videoId", description="The video this comment belongs to."),
    ] = None
    """
    The video this comment belongs to.
    """

    video_timestamps: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="videoTimestamps"),
        pydantic.Field(
            alias="videoTimestamps",
            description='Unique video timestamps in seconds sorted by timestamp. This is derived from text Segments, not from a KV. These may exceed the length of the video since that isn\'t checked at segmentation time. The segmentation rules have changed over time e.g. in the past "10:00 PM" was treated as a timestamp.',
        ),
    ] = None
    """
    Unique video timestamps in seconds sorted by timestamp. This is derived from text Segments, not from a KV. These may exceed the length of the video since that isn't checked at segmentation time. The segmentation rules have changed over time e.g. in the past "10:00 PM" was treated as a timestamp.
    """

    word_entropy: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="wordEntropy"),
        pydantic.Field(alias="wordEntropy", description="Word entropy of the comment."),
    ] = None
    """
    Word entropy of the comment.
    """

    yt_author_channel_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ytAuthorChannelId"),
        pydantic.Field(alias="ytAuthorChannelId", description="The youtube channel id of the comment author."),
    ] = None
    """
    The youtube channel id of the comment author.
    """

    yt_comment_quality_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="ytCommentQualityScore"),
        pydantic.Field(alias="ytCommentQualityScore", description="Existing quality corpus scores."),
    ] = None
    """
    Existing quality corpus scores.
    """

    yt_comment_quality_score2: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="ytCommentQualityScore2"),
        pydantic.Field(alias="ytCommentQualityScore2"),
    ] = None
    yt_comment_quality_score3: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="ytCommentQualityScore3"),
        pydantic.Field(alias="ytCommentQualityScore3"),
    ] = None
    yt_reply_to_item_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ytReplyToItemId"),
        pydantic.Field(
            alias="ytReplyToItemId",
            description="For replies to replies, this contains the parent reply's id. The parent_id field is actually the root stanza_id (not guaranteed AFAIK).",
        ),
    ] = None
    """
    For replies to replies, this contains the parent reply's id. The parent_id field is actually the root stanza_id (not guaranteed AFAIK).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(YoutubeCommentsClusteringMiniStanza)



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .superroot_podcasts_recommendations_podcast_recs_features_explicit_show import (
    SuperrootPodcastsRecommendationsPodcastRecsFeaturesExplicitShow,
)
from .superroot_podcasts_recommendations_podcast_recs_features_user_language import (
    SuperrootPodcastsRecommendationsPodcastRecsFeaturesUserLanguage,
)


class SuperrootPodcastsRecommendationsPodcastRecsFeatures(UniversalBaseModel):
    """
    LINT.IfChange Next ID: 101
    """

    average_duration_seconds_episode: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="averageDurationSecondsEpisode"),
        pydantic.Field(
            alias="averageDurationSecondsEpisode",
            description="Average duration listened per episode. Ignores duration < 10s. Computed offline",
        ),
    ] = None
    """
    Average duration listened per episode. Ignores duration < 10s. Computed offline
    """

    average_duration_seconds_show: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="averageDurationSecondsShow"),
        pydantic.Field(
            alias="averageDurationSecondsShow",
            description="Average duration listened per show. Ignores duration < 10s. Computed offline",
        ),
    ] = None
    """
    Average duration listened per show. Ignores duration < 10s. Computed offline
    """

    average_fraction_episode: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageFractionEpisode"),
        pydantic.Field(
            alias="averageFractionEpisode",
            description="Average fraction of podcast listened per episode. Ignores duration < 10s. Computed offline",
        ),
    ] = None
    """
    Average fraction of podcast listened per episode. Ignores duration < 10s. Computed offline
    """

    average_fraction_show: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageFractionShow"),
        pydantic.Field(
            alias="averageFractionShow",
            description="Average fraction of podcast listened per show. Ignores duration < 10s. Computed offline",
        ),
    ] = None
    """
    Average fraction of podcast listened per show. Ignores duration < 10s. Computed offline
    """

    balanced_lift: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="balancedLift"),
        pydantic.Field(
            alias="balancedLift", description="Per cluster lift where the lift_squashing_factor is set to 0.4"
        ),
    ] = None
    """
    Per cluster lift where the lift_squashing_factor is set to 0.4
    """

    category_match: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="categoryMatch"),
        pydantic.Field(
            alias="categoryMatch",
            description="category_match is a 0 to 1 score depicting how much of the user's listening history matches the categories of this podcast recommendation.",
        ),
    ] = None
    """
    category_match is a 0 to 1 score depicting how much of the user's listening history matches the categories of this podcast recommendation.
    """

    cluster_feed_minutes: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clusterFeedMinutes"),
        pydantic.Field(
            alias="clusterFeedMinutes",
            description="The total minutes listened to this podcast show by users in this cluster",
        ),
    ] = None
    """
    The total minutes listened to this podcast show by users in this cluster
    """

    colistened_show_colisten_affinity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="colistenedShowColistenAffinity"),
        pydantic.Field(
            alias="colistenedShowColistenAffinity",
            description="This captures the probability that this show could have been listened by the user in lieu of what they have subscribed or listened to.",
        ),
    ] = None
    """
    This captures the probability that this show could have been listened by the user in lieu of what they have subscribed or listened to.
    """

    colistened_show_level_rank: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="colistenedShowLevelRank"),
        pydantic.Field(
            alias="colistenedShowLevelRank",
            description="This captures the rank of the podcast show in the colisten candidate generator.",
        ),
    ] = None
    """
    This captures the rank of the podcast show in the colisten candidate generator.
    """

    conv_ai_toxicity_severe_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="convAiToxicitySevereScore"),
        pydantic.Field(alias="convAiToxicitySevereScore"),
    ] = None
    csai_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="csaiScore"),
        pydantic.Field(alias="csaiScore", description="Score of csai safe search score go/safesearch"),
    ] = None
    """
    Score of csai safe search score go/safesearch
    """

    dnn_show_level_rank: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dnnShowLevelRank"),
        pydantic.Field(
            alias="dnnShowLevelRank",
            description="Ordinal rank features like this have been found to be useful in Hermione Recipes, where the top ranked items from a candidate generator is always retained. Ranks are integral values starting with 1 for the highest affinity show.",
        ),
    ] = None
    """
    Ordinal rank features like this have been found to be useful in Hermione Recipes, where the top ranked items from a candidate generator is always retained. Ranks are integral values starting with 1 for the highest affinity show.
    """

    dnn_v2a_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="dnnV2aScore"),
        pydantic.Field(
            alias="dnnV2aScore",
            description="Dot product of user embedding and podcast show embedding from the two tower model v2a",
        ),
    ] = None
    """
    Dot product of user embedding and podcast show embedding from the two tower model v2a
    """

    dnn_v2a_score_sigmoid: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="dnnV2aScoreSigmoid"),
        pydantic.Field(
            alias="dnnV2aScoreSigmoid",
            description="Sigmoid of the score obtained by dot product of user embedding and show embedding. See https://b.corp.google.com/issues/158602034#comment2 for intuition.",
        ),
    ] = None
    """
    Sigmoid of the score obtained by dot product of user embedding and show embedding. See https://b.corp.google.com/issues/158602034#comment2 for intuition.
    """

    duration_total_seconds_episode: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="durationTotalSecondsEpisode"),
        pydantic.Field(
            alias="durationTotalSecondsEpisode",
            description="Total duration listened for this episode by all users. Ignores duration < 10s. Computed offline",
        ),
    ] = None
    """
    Total duration listened for this episode by all users. Ignores duration < 10s. Computed offline
    """

    duration_total_seconds_show: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="durationTotalSecondsShow"),
        pydantic.Field(
            alias="durationTotalSecondsShow",
            description="Total duration listened for this show by all users. Ignores duration < 10s. Computed offline",
        ),
    ] = None
    """
    Total duration listened for this show by all users. Ignores duration < 10s. Computed offline
    """

    episode_duration_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="episodeDurationSec"),
        pydantic.Field(
            alias="episodeDurationSec",
            description="The duration of a single episode, in seconds. - For show documents, this is a duration of a typical recent episode, or an approximation thereof. - For episode documents, this is the duration of the episode itself.",
        ),
    ] = None
    """
    The duration of a single episode, in seconds. - For show documents, this is a duration of a typical recent episode, or an approximation thereof. - For episode documents, this is the duration of the episode itself.
    """

    episode_impressions: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="episodeImpressions"),
        pydantic.Field(alias="episodeImpressions", description="Number of all episode impressions."),
    ] = None
    """
    Number of all episode impressions.
    """

    episode_impressions_past_week: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="episodeImpressionsPastWeek"),
        pydantic.Field(
            alias="episodeImpressionsPastWeek", description="Number of episode impressions during the past week."
        ),
    ] = None
    """
    Number of episode impressions during the past week.
    """

    episodes_published_per_month: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="episodesPublishedPerMonth"),
        pydantic.Field(
            alias="episodesPublishedPerMonth",
            description="How frequently are podcasts published by this show. To see publishing frequency calculation go here: http://shortn/_6zzfyEpBRq",
        ),
    ] = None
    """
    How frequently are podcasts published by this show. To see publishing frequency calculation go here: http://shortn/_6zzfyEpBRq
    """

    explicit_show: typing_extensions.Annotated[
        typing.Optional[SuperrootPodcastsRecommendationsPodcastRecsFeaturesExplicitShow],
        FieldMetadata(alias="explicitShow"),
        pydantic.Field(alias="explicitShow", description="Whether the show is marked as explicit by the authors"),
    ] = None
    """
    Whether the show is marked as explicit by the authors
    """

    feed_pagerank: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="feedPagerank"),
        pydantic.Field(
            alias="feedPagerank",
            description="Scaled pagerank score for the feed url in [0..1]. Not to be confused with pagerank above, which measures the pagerank for the feed's homepage.",
        ),
    ] = None
    """
    Scaled pagerank score for the feed url in [0..1]. Not to be confused with pagerank above, which measures the pagerank for the feed's homepage.
    """

    final_reaction_boost_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="finalReactionBoostScore"),
        pydantic.Field(
            alias="finalReactionBoostScore",
            description="final reaction boost score computed from positive_reaction_boost_score and negative_reaction_boost_score. The score will be applied as a multiplier on the ranking score to adjust the ranking.",
        ),
    ] = None
    """
    final reaction boost score computed from positive_reaction_boost_score and negative_reaction_boost_score. The score will be applied as a multiplier on the ranking score to adjust the ranking.
    """

    fraction_total_episode: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="fractionTotalEpisode"),
        pydantic.Field(
            alias="fractionTotalEpisode",
            description="Some of all fraction of this listened by users. Ignores duration < 10s. Computed offline",
        ),
    ] = None
    """
    Some of all fraction of this listened by users. Ignores duration < 10s. Computed offline
    """

    fraction_total_show: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="fractionTotalShow"),
        pydantic.Field(
            alias="fractionTotalShow",
            description="Some of all fraction of this show listened by users. Ignores duration < 10s. Computed offline",
        ),
    ] = None
    """
    Some of all fraction of this show listened by users. Ignores duration < 10s. Computed offline
    """

    fringe_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="fringeScore"),
        pydantic.Field(alias="fringeScore", description="Score of fringe safe search score go/safesearch"),
    ] = None
    """
    Score of fringe safe search score go/safesearch
    """

    global_prob: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="globalProb"),
        pydantic.Field(
            alias="globalProb", description="Probability of a random user listening to this podcast randomly"
        ),
    ] = None
    """
    Probability of a random user listening to this podcast randomly
    """

    in_cluster_prob: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="inClusterProb"),
        pydantic.Field(
            alias="inClusterProb",
            description="Probability of a random user from this cluster listening to this podcast randomly (K-means specific feature)",
        ),
    ] = None
    """
    Probability of a random user from this cluster listening to this podcast randomly (K-means specific feature)
    """

    is_canonical: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isCanonical"),
        pydantic.Field(
            alias="isCanonical", description="A binary value based on whether this is a canonical source for a cluster."
        ),
    ] = None
    """
    A binary value based on whether this is a canonical source for a cluster.
    """

    kmeans_show_level_rank: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="kmeansShowLevelRank"),
        pydantic.Field(
            alias="kmeansShowLevelRank",
            description="Ranks are integral values starting with 1 for the highest affinity show.",
        ),
    ] = None
    """
    Ranks are integral values starting with 1 for the highest affinity show.
    """

    language_match: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="languageMatch"),
        pydantic.Field(
            alias="languageMatch", description="How much of user listening history match the language of this episode"
        ),
    ] = None
    """
    How much of user listening history match the language of this episode
    """

    link_ownership_verified: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="linkOwnershipVerified"),
        pydantic.Field(
            alias="linkOwnershipVerified", description="Ownership verification status for the episode page URL."
        ),
    ] = None
    """
    Ownership verification status for the episode page URL.
    """

    listen_time_min: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="listenTimeMin"),
        pydantic.Field(alias="listenTimeMin", description="Number of minutes of podcasts listened by the user"),
    ] = None
    """
    Number of minutes of podcasts listened by the user
    """

    listened_show_level_rank: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="listenedShowLevelRank"),
        pydantic.Field(
            alias="listenedShowLevelRank",
            description="The rank of the show in the top listened shows candidate generator. Ranks are integral values starting with 1 for the highest affinity show.",
        ),
    ] = None
    """
    The rank of the show in the top listened shows candidate generator. Ranks are integral values starting with 1 for the highest affinity show.
    """

    listened_show_listening_affinity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="listenedShowListeningAffinity"),
        pydantic.Field(
            alias="listenedShowListeningAffinity",
            description="This captures the fraction of total listening time accounted for by this show.",
        ),
    ] = None
    """
    This captures the fraction of total listening time accounted for by this show.
    """

    location_feature_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="locationFeatureId"),
        pydantic.Field(
            alias="locationFeatureId", description="Feature ID of a location. For more info, see go/feature-id."
        ),
    ] = None
    """
    Feature ID of a location. For more info, see go/feature-id.
    """

    long_user_listening_webref_similarity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="longUserListeningWebrefSimilarity"),
        pydantic.Field(
            alias="longUserListeningWebrefSimilarity",
            description="Match score between user listening mids and episode webref entities, where the listening can have happened at any time in the past. Values are in a 0.0 to 1.0 range.",
        ),
    ] = None
    """
    Match score between user listening mids and episode webref entities, where the listening can have happened at any time in the past. Values are in a 0.0 to 1.0 range.
    """

    medical_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="medicalScore"),
        pydantic.Field(alias="medicalScore", description="Score of medical safe search score go/safesearch"),
    ] = None
    """
    Score of medical safe search score go/safesearch
    """

    medium_user_listening_webref_similarity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="mediumUserListeningWebrefSimilarity"),
        pydantic.Field(
            alias="mediumUserListeningWebrefSimilarity",
            description="Match score between user listening mids and episode webref entities, where the listening is limited to last two mohths activity. Values are in a 0.0 to 1.0 range.",
        ),
    ] = None
    """
    Match score between user listening mids and episode webref entities, where the listening is limited to last two mohths activity. Values are in a 0.0 to 1.0 range.
    """

    negative_reaction_boost_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="negativeReactionBoostScore"),
        pydantic.Field(
            alias="negativeReactionBoostScore",
            description="boost score from the similarity between the candidate and the shows with user negative feedback, currently the score will be applied directly to the final ranking score: go/podcast-reaction-reranking-v1, but can be used as reranker model feature in the future.",
        ),
    ] = None
    """
    boost score from the similarity between the candidate and the shows with user negative feedback, currently the score will be applied directly to the final ranking score: go/podcast-reaction-reranking-v1, but can be used as reranker model feature in the future.
    """

    niche_lift: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="nicheLift"),
        pydantic.Field(alias="nicheLift", description="Per cluster lift where the lift_squashing_factor is set to +2"),
    ] = None
    """
    Per cluster lift where the lift_squashing_factor is set to +2
    """

    num_listeners_in_kmeans_cluster: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numListenersInKmeansCluster"),
        pydantic.Field(alias="numListenersInKmeansCluster", description="The number of users in this k-means cluster."),
    ] = None
    """
    The number of users in this k-means cluster.
    """

    num_listeners_to_show_in_kmeans_cluster: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numListenersToShowInKmeansCluster"),
        pydantic.Field(
            alias="numListenersToShowInKmeansCluster",
            description="The number of users in the k-means cluster who have listened to this feed.",
        ),
    ] = None
    """
    The number of users in the k-means cluster who have listened to this feed.
    """

    num_listens: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numListens"),
        pydantic.Field(alias="numListens", description="Number of podcasts listened by the user"),
    ] = None
    """
    Number of podcasts listened by the user
    """

    num_subscribers_show: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numSubscribersShow"),
        pydantic.Field(
            alias="numSubscribersShow",
            description="From: indexing/speech/proto/colisten-matrix.proto The number of subscribers for this podcast series.",
        ),
    ] = None
    """
    From: indexing/speech/proto/colisten-matrix.proto The number of subscribers for this podcast series.
    """

    num_unique_listeners_show: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numUniqueListenersShow"),
        pydantic.Field(
            alias="numUniqueListenersShow",
            description="From: indexing/speech/proto/colisten-matrix.proto Absolute number of unique listeners during the past month.",
        ),
    ] = None
    """
    From: indexing/speech/proto/colisten-matrix.proto Absolute number of unique listeners during the past month.
    """

    offensive_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="offensiveScore"),
        pydantic.Field(alias="offensiveScore", description="Score of offensive safe search score go/safesearch"),
    ] = None
    """
    Score of offensive safe search score go/safesearch
    """

    pe_duration_score_episode: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="peDurationScoreEpisode"),
        pydantic.Field(alias="peDurationScoreEpisode"),
    ] = None
    pe_duration_score_show: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="peDurationScoreShow"), pydantic.Field(alias="peDurationScoreShow")
    ] = None
    pe_duration_total_score_episode: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="peDurationTotalScoreEpisode"),
        pydantic.Field(alias="peDurationTotalScoreEpisode"),
    ] = None
    pe_duration_total_score_show: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="peDurationTotalScoreShow"),
        pydantic.Field(alias="peDurationTotalScoreShow"),
    ] = None
    pe_fraction_score_episode: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="peFractionScoreEpisode"),
        pydantic.Field(alias="peFractionScoreEpisode"),
    ] = None
    pe_fraction_score_show: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="peFractionScoreShow"), pydantic.Field(alias="peFractionScoreShow")
    ] = None
    pe_fraction_total_score_episode: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="peFractionTotalScoreEpisode"),
        pydantic.Field(alias="peFractionTotalScoreEpisode"),
    ] = None
    pe_fraction_total_score_show: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="peFractionTotalScoreShow"),
        pydantic.Field(alias="peFractionTotalScoreShow"),
    ] = None
    pe_listen_score_episode: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="peListenScoreEpisode"),
        pydantic.Field(alias="peListenScoreEpisode"),
    ] = None
    pe_listen_score_show: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="peListenScoreShow"),
        pydantic.Field(
            alias="peListenScoreShow",
            description="Anima User Embedding based features. Dot product of Anima User Embedding and podcast embeddings from UserEmbeddingBasedSignals (podcasts/quality/proto/ranking_signals.proto)",
        ),
    ] = None
    """
    Anima User Embedding based features. Dot product of Anima User Embedding and podcast embeddings from UserEmbeddingBasedSignals (podcasts/quality/proto/ranking_signals.proto)
    """

    pe_listen_total_score_episode: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="peListenTotalScoreEpisode"),
        pydantic.Field(alias="peListenTotalScoreEpisode"),
    ] = None
    pe_listen_total_score_show: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="peListenTotalScoreShow"),
        pydantic.Field(alias="peListenTotalScoreShow"),
    ] = None
    popular_lift: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="popularLift"),
        pydantic.Field(
            alias="popularLift", description="Per cluster lift where the lift_squashing_factor is set to -3"
        ),
    ] = None
    """
    Per cluster lift where the lift_squashing_factor is set to -3
    """

    porn_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pornScore"),
        pydantic.Field(alias="pornScore", description="Score of porn safe search score go/safesearch"),
    ] = None
    """
    Score of porn safe search score go/safesearch
    """

    positive_reaction_boost_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="positiveReactionBoostScore"),
        pydantic.Field(
            alias="positiveReactionBoostScore",
            description="boost score from the similarity between the candidate and the shows with user positive feedback, currently the score will be applied directly to the final ranking score: go/podcast-reaction-reranking-v1, but can be used as reranker model feature in the future.",
        ),
    ] = None
    """
    boost score from the similarity between the candidate and the shows with user positive feedback, currently the score will be applied directly to the final ranking score: go/podcast-reaction-reranking-v1, but can be used as reranker model feature in the future.
    """

    query_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="queryLanguage"),
        pydantic.Field(alias="queryLanguage", description="This is the language extracted from the query_language."),
    ] = None
    """
    This is the language extracted from the query_language.
    """

    rank: typing.Optional[str] = pydantic.Field(default=None)
    """
    The index in the list of most popular podcasts.
    """

    rank_percent_contrib: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="rankPercentContrib"),
        pydantic.Field(
            alias="rankPercentContrib",
            description="rank_percent_contrib = 100 / ( 1 + rank_percent ) Here rank_percent was derived from show level data in Wernicke corpus So if rank_percent of a feed was 3, then the feature value would be: 100 / (1 + 3) = 25. This indicator falls off quickly from 100 to almost 1 as we go from rank_percent 0 to 100.",
        ),
    ] = None
    """
    rank_percent_contrib = 100 / ( 1 + rank_percent ) Here rank_percent was derived from show level data in Wernicke corpus So if rank_percent of a feed was 3, then the feature value would be: 100 / (1 + 3) = 25. This indicator falls off quickly from 100 to almost 1 as we go from rank_percent 0 to 100.
    """

    recent_user_listening_webref_similarity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="recentUserListeningWebrefSimilarity"),
        pydantic.Field(
            alias="recentUserListeningWebrefSimilarity",
            description="Match score between user listening mids and episode webref entities, where the listening is limited to recent activity. Values are in a 0.0 to 1.0 range.",
        ),
    ] = None
    """
    Match score between user listening mids and episode webref entities, where the listening is limited to recent activity. Values are in a 0.0 to 1.0 range.
    """

    seconds_since_publication: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="secondsSincePublication"),
        pydantic.Field(
            alias="secondsSincePublication",
            description="A reranking feature showing the age of the episode that is being recommended. This is computed as (current time - publication_time) publication_time of the episode is defined: (http://shortn/_S46Ouk5ZWW) publication_time is specified as seconds since Unix Epoch.",
        ),
    ] = None
    """
    A reranking feature showing the age of the episode that is being recommended. This is computed as (current time - publication_time) publication_time of the episode is defined: (http://shortn/_S46Ouk5ZWW) publication_time is specified as seconds since Unix Epoch.
    """

    show_base_quality: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="showBaseQuality"),
        pydantic.Field(
            alias="showBaseQuality",
            description="Base quality of the document, used as a multiplier for the query-specific score. Should be in [0, 1] range. See: http://g3doc/indexing/moonshine/generic/g3doc/doc/scoring",
        ),
    ] = None
    """
    Base quality of the document, used as a multiplier for the query-specific score. Should be in [0, 1] range. See: http://g3doc/indexing/moonshine/generic/g3doc/doc/scoring
    """

    show_impressions: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="showImpressions"),
        pydantic.Field(alias="showImpressions", description="Number of show episode impressions."),
    ] = None
    """
    Number of show episode impressions.
    """

    show_impressions_past_week: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="showImpressionsPastWeek"),
        pydantic.Field(alias="showImpressionsPastWeek", description="Number of show impressions during the past week."),
    ] = None
    """
    Number of show impressions during the past week.
    """

    show_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="showLanguage"),
        pydantic.Field(alias="showLanguage", description="Language of the show from show data."),
    ] = None
    """
    Language of the show from show data.
    """

    show_only_impressions: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="showOnlyImpressions"),
        pydantic.Field(
            alias="showOnlyImpressions",
            description="Show only impressions. Doesn't include shows of episode impressions.",
        ),
    ] = None
    """
    Show only impressions. Doesn't include shows of episode impressions.
    """

    show_only_impressions_past_week: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="showOnlyImpressionsPastWeek"),
        pydantic.Field(alias="showOnlyImpressionsPastWeek"),
    ] = None
    show_popular_rank: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="showPopularRank"),
        pydantic.Field(
            alias="showPopularRank", description="Expresses the absolute popularity rank within all documents."
        ),
    ] = None
    """
    Expresses the absolute popularity rank within all documents.
    """

    spoof_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="spoofScore"),
        pydantic.Field(alias="spoofScore", description="Score of spoof safe search score go/safesearch"),
    ] = None
    """
    Score of spoof safe search score go/safesearch
    """

    subscribed_show_listening_affinity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="subscribedShowListeningAffinity"),
        pydantic.Field(
            alias="subscribedShowListeningAffinity",
            description="This captures the fraction of total listening time accounted for by this subscribed show.",
        ),
    ] = None
    """
    This captures the fraction of total listening time accounted for by this subscribed show.
    """

    subscription_show_level_rank: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="subscriptionShowLevelRank"),
        pydantic.Field(
            alias="subscriptionShowLevelRank",
            description="The rank of the show in the subscription candidate generator. Ranks are integral values starting with 1 for the highest subscribed affinity show.",
        ),
    ] = None
    """
    The rank of the show in the subscription candidate generator. Ranks are integral values starting with 1 for the highest subscribed affinity show.
    """

    surface: typing.Optional[str] = None
    trending_score_percent: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="trendingScorePercent"),
        pydantic.Field(
            alias="trendingScorePercent", description="Show level trending score percent from Wernicke corpus."
        ),
    ] = None
    """
    Show level trending score percent from Wernicke corpus.
    """

    ulp_language: typing_extensions.Annotated[
        typing.Optional[typing.List[SuperrootPodcastsRecommendationsPodcastRecsFeaturesUserLanguage]],
        FieldMetadata(alias="ulpLanguage"),
        pydantic.Field(
            alias="ulpLanguage", description="Inferred language preferences of the user with their probabilities."
        ),
    ] = None
    """
    Inferred language preferences of the user with their probabilities.
    """

    ulp_language_match: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="ulpLanguageMatch"),
        pydantic.Field(alias="ulpLanguageMatch", description="How much of ulp match the language of this episode"),
    ] = None
    """
    How much of ulp match the language of this episode
    """

    user_cluster_distance: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="userClusterDistance"),
        pydantic.Field(
            alias="userClusterDistance",
            description="The distance between user's Anima embedding and the centroid of the cluster in k-means.",
        ),
    ] = None
    """
    The distance between user's Anima embedding and the centroid of the cluster in k-means.
    """

    user_interests_salient_similarity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="userInterestsSalientSimilarity"),
        pydantic.Field(
            alias="userInterestsSalientSimilarity",
            description="Match score between user interest mids and episode salient entities. in a 0.0 to 1.0 range.",
        ),
    ] = None
    """
    Match score between user interest mids and episode salient entities. in a 0.0 to 1.0 range.
    """

    user_interests_webref_similarity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="userInterestsWebrefSimilarity"),
        pydantic.Field(
            alias="userInterestsWebrefSimilarity",
            description="Match score between user interest mids and episode webref entities. in a 0.0 to 1.0 range.",
        ),
    ] = None
    """
    Match score between user interest mids and episode webref entities. in a 0.0 to 1.0 range.
    """

    user_language: typing_extensions.Annotated[
        typing.Optional[typing.List[SuperrootPodcastsRecommendationsPodcastRecsFeaturesUserLanguage]],
        FieldMetadata(alias="userLanguage"),
        pydantic.Field(
            alias="userLanguage", description="Language of shows in user history and how much they listened to each."
        ),
    ] = None
    """
    Language of shows in user history and how much they listened to each.
    """

    violence_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="violenceScore"),
        pydantic.Field(alias="violenceScore", description="Score of violence safe search score go/safesearch"),
    ] = None
    """
    Score of violence safe search score go/safesearch
    """

    vulgar_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="vulgarScore"),
        pydantic.Field(alias="vulgarScore", description="Score of vulgar safe search score go/safesearch"),
    ] = None
    """
    Score of vulgar safe search score go/safesearch
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

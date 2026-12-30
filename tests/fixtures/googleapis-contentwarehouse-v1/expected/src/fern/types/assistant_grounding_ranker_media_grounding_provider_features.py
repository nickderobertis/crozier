

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_grounding_ranker_media_grounding_provider_features_album_release_type import (
    AssistantGroundingRankerMediaGroundingProviderFeaturesAlbumReleaseType,
)
from .assistant_grounding_ranker_media_grounding_provider_features_ambiguity_classifier import (
    AssistantGroundingRankerMediaGroundingProviderFeaturesAmbiguityClassifier,
)
from .assistant_grounding_ranker_media_grounding_provider_features_media_account_type import (
    AssistantGroundingRankerMediaGroundingProviderFeaturesMediaAccountType,
)
from .assistant_grounding_ranker_media_grounding_provider_features_media_content_type import (
    AssistantGroundingRankerMediaGroundingProviderFeaturesMediaContentType,
)
from .assistant_grounding_ranker_media_grounding_provider_features_type import (
    AssistantGroundingRankerMediaGroundingProviderFeaturesType,
)


class AssistantGroundingRankerMediaGroundingProviderFeatures(UniversalBaseModel):
    """
    Features to be passed from Media GP to HGR. Next ID: 21
    """

    album_release_type: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerMediaGroundingProviderFeaturesAlbumReleaseType],
        FieldMetadata(alias="albumReleaseType"),
        pydantic.Field(alias="albumReleaseType", description="Release type for an album container."),
    ] = None
    """
    Release type for an album container.
    """

    ambiguity_classifier: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerMediaGroundingProviderFeaturesAmbiguityClassifier],
        FieldMetadata(alias="ambiguityClassifier"),
        pydantic.Field(alias="ambiguityClassifier", description="Temporary ambiguity classifier signals."),
    ] = None
    """
    Temporary ambiguity classifier signals.
    """

    entity_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="entityMid"),
        pydantic.Field(
            alias="entityMid", description="Mid of the media item. This is currently only used in manual rules."
        ),
    ] = None
    """
    Mid of the media item. This is currently only used in manual rules.
    """

    has_cast_video_deeplink: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasCastVideoDeeplink"),
        pydantic.Field(
            alias="hasCastVideoDeeplink",
            description="True if the candidate has a CAST_VIDEO deeplink regardless of which provider was chosen.",
        ),
    ] = None
    """
    True if the candidate has a CAST_VIDEO deeplink regardless of which provider was chosen.
    """

    has_type_semantic_edge: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasTypeSemanticEdge"),
        pydantic.Field(
            alias="hasTypeSemanticEdge",
            description="True if the argument's type was explicitly mentioned in the query.",
        ),
    ] = None
    """
    True if the argument's type was explicitly mentioned in the query.
    """

    is_cast_video: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isCastVideo"),
        pydantic.Field(
            alias="isCastVideo",
            description="Whether the candidate is YouTube CAST_VIDEO candidate. CAST_VIDEO is a deeplink platform. This signal will be used to promote YouTube Music screenful candidates with CAST_VIDEO platform for free users because free users cannot get exact entities in screenless response and can get exact entities with ads in screenful response.",
        ),
    ] = None
    """
    Whether the candidate is YouTube CAST_VIDEO candidate. CAST_VIDEO is a deeplink platform. This signal will be used to promote YouTube Music screenful candidates with CAST_VIDEO platform for free users because free users cannot get exact entities in screenless response and can get exact entities with ads in screenful response.
    """

    is_exclusive_original_provider: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isExclusiveOriginalProvider"),
        pydantic.Field(
            alias="isExclusiveOriginalProvider",
            description='True if the media item in Binding Set is exclusively available on the provider in Binding set. Example: "Stranger things" is exclusive to "Netflix".',
        ),
    ] = None
    """
    True if the media item in Binding Set is exclusively available on the provider in Binding set. Example: "Stranger things" is exclusive to "Netflix".
    """

    is_media_search_query_subset_of_entity_name_and_artist: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isMediaSearchQuerySubsetOfEntityNameAndArtist"),
        pydantic.Field(
            alias="isMediaSearchQuerySubsetOfEntityNameAndArtist",
            description="True if the media search query is included in the entity name and artists.",
        ),
    ] = None
    """
    True if the media search query is included in the entity name and artists.
    """

    is_most_recent_song_album_ambiguous: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isMostRecentSongAlbumAmbiguous"),
        pydantic.Field(alias="isMostRecentSongAlbumAmbiguous"),
    ] = None
    is_seed_radio: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSeedRadio"),
        pydantic.Field(alias="isSeedRadio", description="True if the media deeplink has tag SEED_RADIO."),
    ] = None
    """
    True if the media deeplink has tag SEED_RADIO.
    """

    is_seed_radio_request: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSeedRadioRequest"),
        pydantic.Field(alias="isSeedRadioRequest", description="True if the user requests seed radio."),
    ] = None
    """
    True if the user requests seed radio.
    """

    is_self_reported_svod_provider: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSelfReportedSvodProvider"),
        pydantic.Field(
            alias="isSelfReportedSvodProvider",
            description="Provider is a self(user) reported subscripted provider https://g3doc.corp.google.com/knowledge/g3doc/ump/development/GetProviderAffinity.md?cl=head",
        ),
    ] = None
    """
    Provider is a self(user) reported subscripted provider https://g3doc.corp.google.com/knowledge/g3doc/ump/development/GetProviderAffinity.md?cl=head
    """

    is_youtube_music_seeking: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isYoutubeMusicSeeking"),
        pydantic.Field(
            alias="isYoutubeMusicSeeking", description="Indicates whether this is youtube content seeking music."
        ),
    ] = None
    """
    Indicates whether this is youtube content seeking music.
    """

    media_account_type: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerMediaGroundingProviderFeaturesMediaAccountType],
        FieldMetadata(alias="mediaAccountType"),
        pydantic.Field(alias="mediaAccountType", description="Account Type of the user for the provider"),
    ] = None
    """
    Account Type of the user for the provider
    """

    media_content_type: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerMediaGroundingProviderFeaturesMediaContentType],
        FieldMetadata(alias="mediaContentType"),
        pydantic.Field(
            alias="mediaContentType",
            description="MediaAquaAction::media_content_type from interpretation. It can be used for cross-content type ranking, for example, if a candidate's content type does not match this content type from interpretation, this candidate will be slightly demoted. Also, we might avoid fetching some signals when the content type is generic music, since some content types do not need ranking.",
        ),
    ] = None
    """
    MediaAquaAction::media_content_type from interpretation. It can be used for cross-content type ranking, for example, if a candidate's content type does not match this content type from interpretation, this candidate will be slightly demoted. Also, we might avoid fetching some signals when the content type is generic music, since some content types do not need ranking.
    """

    msc_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="mscRate"),
        pydantic.Field(
            alias="mscRate",
            description="MSC(Media Short Click) rate. MSC rate = total number of MSC events / total number of MSC candidates The event is considered as MSC candidate if the event is a media seeking query(excluding follow-ons) and the media result is successfully fulfilled. The event is MSC event if any of the following is in the following queries within 30 secs: FOLLOWED_BY_DUPLICATE FOLLOWED_BY_ADD_OR_DELETE_MANUAL_REFINEMENT FOLLOWED_BY_SAME_VERTICAL (MEDIA) FOLLOWED_BY_STOP More details: go/media-ranking, go/billboard-navboost, go/magma-music-actions-efrac",
        ),
    ] = None
    """
    MSC(Media Short Click) rate. MSC rate = total number of MSC events / total number of MSC candidates The event is considered as MSC candidate if the event is a media seeking query(excluding follow-ons) and the media result is successfully fulfilled. The event is MSC event if any of the following is in the following queries within 30 secs: FOLLOWED_BY_DUPLICATE FOLLOWED_BY_ADD_OR_DELETE_MANUAL_REFINEMENT FOLLOWED_BY_SAME_VERTICAL (MEDIA) FOLLOWED_BY_STOP More details: go/media-ranking, go/billboard-navboost, go/magma-music-actions-efrac
    """

    scubed_p_sai_music: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="scubedPSaiMusic"),
        pydantic.Field(
            alias="scubedPSaiMusic",
            description="Scubed predicted SAI value (pSAI - SCUBED_MUSIC_ACTIONS) for music populated by a regression model that incorporates a BERT model signal as well as other Scubed signals.",
        ),
    ] = None
    """
    Scubed predicted SAI value (pSAI - SCUBED_MUSIC_ACTIONS) for music populated by a regression model that incorporates a BERT model signal as well as other Scubed signals.
    """

    scubed_p_sai_tvm: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="scubedPSaiTvm"),
        pydantic.Field(
            alias="scubedPSaiTvm",
            description="Scubed predicted SAI value (pSAI - SCUBED_TVM_ACTIONS) for music populated by a regression model that incorporates a BERT model signal as well as other Scubed signals.",
        ),
    ] = None
    """
    Scubed predicted SAI value (pSAI - SCUBED_TVM_ACTIONS) for music populated by a regression model that incorporates a BERT model signal as well as other Scubed signals.
    """

    type: typing.Optional[AssistantGroundingRankerMediaGroundingProviderFeaturesType] = pydantic.Field(default=None)
    """
    Type of the media item.
    """

    youtube_confidence_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="youtubeConfidenceScore"),
        pydantic.Field(alias="youtubeConfidenceScore"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

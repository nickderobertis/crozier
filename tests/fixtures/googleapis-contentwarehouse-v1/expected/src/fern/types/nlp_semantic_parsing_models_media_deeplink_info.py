

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_media_deeplink_info_action_type import (
    NlpSemanticParsingModelsMediaDeeplinkInfoActionType,
)
from .nlp_semantic_parsing_models_media_deeplink_info_offer_item import (
    NlpSemanticParsingModelsMediaDeeplinkInfoOfferItem,
)
from .nlp_semantic_parsing_models_media_deeplink_info_platform_item import (
    NlpSemanticParsingModelsMediaDeeplinkInfoPlatformItem,
)
from .nlp_semantic_parsing_models_media_deeplink_info_tag_item import NlpSemanticParsingModelsMediaDeeplinkInfoTagItem
from .nlp_semantic_parsing_models_media_deeplink_info_time_window import (
    NlpSemanticParsingModelsMediaDeeplinkInfoTimeWindow,
)
from .nlp_semantic_parsing_models_media_paid_offer_detail import NlpSemanticParsingModelsMediaPaidOfferDetail
from .nlp_semantic_parsing_models_media_you_tube_deeplink_info import NlpSemanticParsingModelsMediaYouTubeDeeplinkInfo


class NlpSemanticParsingModelsMediaDeeplinkInfo(UniversalBaseModel):
    """
    Provider deeplink and associated metadata, in particular restrictions on platform and user's subscription. Next ID: 18
    """

    action_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaDeeplinkInfoActionType],
        FieldMetadata(alias="actionType"),
        pydantic.Field(
            alias="actionType",
            description="The type of the deeplink. Sometimes the deeplink is not only used for playing media, but also used for other actions. For example, the deeplink could be for playing a movie trailer from YouTube or recording a movie from YouTube TV.",
        ),
    ] = None
    """
    The type of the deeplink. Sometimes the deeplink is not only used for playing media, but also used for other actions. For example, the deeplink could be for playing a movie trailer from YouTube or recording a movie from YouTube TV.
    """

    blacklisted_country: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="blacklistedCountry"),
        pydantic.Field(
            alias="blacklistedCountry",
            description='The upper-case, III country code, e.g., "US", in which the deeplink cannot play. For possible values, see: google3/i18n/identifiers/regioncode.h google3/java/com/google/i18n/identifiers/RegionCode.java For details on converting to and from ISO country codes, see http://iii-howto#GettingCanonRegionCodes.',
        ),
    ] = None
    """
    The upper-case, III country code, e.g., "US", in which the deeplink cannot play. For possible values, see: google3/i18n/identifiers/regioncode.h google3/java/com/google/i18n/identifiers/RegionCode.java For details on converting to and from ISO country codes, see http://iii-howto#GettingCanonRegionCodes.
    """

    country: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The upper-case, III country code, e.g., "US", in which the deeplink can play. If unset or has "earth" (b/72566951), means the deeplink can be used world-wide except in |blacklisted_country| list. For possible values, see: google3/i18n/identifiers/regioncode.h google3/java/com/google/i18n/identifiers/RegionCode.java For details on converting to and from ISO country codes, see http://iii-howto#GettingCanonRegionCodes.
    """

    deeplink: typing.Optional[str] = pydantic.Field(default=None)
    """
    Deeplink to the media. This deeplink is meant to be send to the provider app on available platforms without any modifications. Required.
    """

    deeplink_for_execution: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deeplinkForExecution"),
        pydantic.Field(
            alias="deeplinkForExecution",
            description='Some providers give us an opaque, unstable deeplink to use at execution-time. E.g. see http://go/collab-ranking-nl-uri#heading=h.ndmdfw388tk3 Such a deeplink is not useful for logging, caching, comparing to other candidate deeplinks, etc. So most fulfillment code will want the traditional, stable deeplink that can be interpreted, parsed, cached, etc (found in the "deeplink" field, above). But this opaque, unstable deeplink (if non-empty) must be included in the music initiation clientop.',
        ),
    ] = None
    """
    Some providers give us an opaque, unstable deeplink to use at execution-time. E.g. see http://go/collab-ranking-nl-uri#heading=h.ndmdfw388tk3 Such a deeplink is not useful for logging, caching, comparing to other candidate deeplinks, etc. So most fulfillment code will want the traditional, stable deeplink that can be interpreted, parsed, cached, etc (found in the "deeplink" field, above). But this opaque, unstable deeplink (if non-empty) must be included in the music initiation clientop.
    """

    incompatible_with_credentials: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="incompatibleWithCredentials"),
        pydantic.Field(
            alias="incompatibleWithCredentials",
            description="Indicate whether the deeplink is compatible with credentials. If true, CCS will not send the credentials to cast app. Currently this field is only used for voice-follow on cases on smart displays.",
        ),
    ] = None
    """
    Indicate whether the deeplink is compatible with credentials. If true, CCS will not send the credentials to cast app. Currently this field is only used for voice-follow on cases on smart displays.
    """

    offer: typing.Optional[typing.List[NlpSemanticParsingModelsMediaDeeplinkInfoOfferItem]] = pydantic.Field(
        default=None
    )
    """
    List of offers that allow user to access the deeplink, that is if the list contains PREMIUM_SUBSCRIPTION and BASIC_SUBSCRIPTION users that have either premium or basic subscription can use the deeplink. If the list is empty it means that there are no subscription restrictions.
    """

    paid_offer_detail: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingModelsMediaPaidOfferDetail]],
        FieldMetadata(alias="paidOfferDetail"),
        pydantic.Field(
            alias="paidOfferDetail",
            description='This field is only used when "offer" includes a PAY_PER_USE. When "offer" includes a PAY_PER_USE, paid_offer_detail will contain offers for BUY and RENT offer_types with associated cost info.',
        ),
    ] = None
    """
    This field is only used when "offer" includes a PAY_PER_USE. When "offer" includes a PAY_PER_USE, paid_offer_detail will contain offers for BUY and RENT offer_types with associated cost info.
    """

    platform: typing.Optional[typing.List[NlpSemanticParsingModelsMediaDeeplinkInfoPlatformItem]] = pydantic.Field(
        default=None
    )
    """
    List of platforms that support the deeplink. If the list is empty it means that there are no platform restrictions.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Document scores which are used for ranking action links. Document scores might come from CDOC in Raffia or other indexing systems. For example, for web pages, the score shows how likely the web page (composite doc) which generated this link refers to the given entity or how close a particular entity is with the given composite doc. For the larger design, please see go/ma_dedup. For PACIFIC_COLLAB_RANKING deeplink, the score is the normalized confidence score returned by partner for fulfillment candidate. For pivot candidates, the score is calculated with the index of the alternative results.
    """

    subscription_package_name: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="subscriptionPackageName"),
        pydantic.Field(
            alias="subscriptionPackageName",
            description="Name of subscription packages which are granted access to this deeplink. This is to match exactly the end users authentication system. This is to be used if the offer is BASIC_SUBSCRIPTION or PREMIUM_SUBSCRIPTION. There can be multiple packages -- the user needs only to authenticate with a single package. For more information please see: go/subscription-package",
        ),
    ] = None
    """
    Name of subscription packages which are granted access to this deeplink. This is to match exactly the end users authentication system. This is to be used if the offer is BASIC_SUBSCRIPTION or PREMIUM_SUBSCRIPTION. There can be multiple packages -- the user needs only to authenticate with a single package. For more information please see: go/subscription-package
    """

    tag: typing.Optional[typing.List[NlpSemanticParsingModelsMediaDeeplinkInfoTagItem]] = pydantic.Field(default=None)
    """
    Tags associated with the content played by this deeplink. In the common case, the deeplink is supposed to specify a music entity within the provider's inventory, and the provider app should decide the actual content based on the user's account profile (e.g., for a deeplink to an artist, playing tracks from the artist or similar artists, and for a song, playing the official album recording of the song). But in some cases, the deeplink belong to special content. For example, for an artist a seed radio based on the artist, and a live or karaoke version of a song. We use this field to mark such special content types.
    """

    valid_time_window: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaDeeplinkInfoTimeWindow],
        FieldMetadata(alias="validTimeWindow"),
        pydantic.Field(
            alias="validTimeWindow",
            description="A time window in which the deeplink is valid. If not set, the deeplink is considered valid.",
        ),
    ] = None
    """
    A time window in which the deeplink is valid. If not set, the deeplink is considered valid.
    """

    vui_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="vuiId"),
        pydantic.Field(
            alias="vuiId", description="DEPRECATED: This field is ignored by understanding and fulfillment."
        ),
    ] = None
    """
    DEPRECATED: This field is ignored by understanding and fulfillment.
    """

    youtube_deeplink_info: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaYouTubeDeeplinkInfo],
        FieldMetadata(alias="youtubeDeeplinkInfo"),
        pydantic.Field(
            alias="youtubeDeeplinkInfo", description="Additional info specific to YouTube Deeplink (if applicable)."
        ),
    ] = None
    """
    Additional info specific to YouTube Deeplink (if applicable).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

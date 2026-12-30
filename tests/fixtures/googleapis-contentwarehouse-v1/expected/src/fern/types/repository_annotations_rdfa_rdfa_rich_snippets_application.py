

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_calypso_apps_universal_au_live_ops_detail_info import QualityCalypsoAppsUniversalAuLiveOpsDetailInfo
from .quality_calypso_apps_universal_image_data import QualityCalypsoAppsUniversalImageData
from .repository_annotations_rdfa_breadcrumbs import RepositoryAnnotationsRdfaBreadcrumbs
from .repository_annotations_rdfa_rdfa_rich_snippets_application_app_type_data import (
    RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationAppTypeData,
)
from .repository_annotations_rdfa_rdfa_rich_snippets_application_country_price import (
    RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationCountryPrice,
)
from .repository_annotations_rdfa_rdfa_rich_snippets_application_localized_trusted_genome import (
    RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationLocalizedTrustedGenome,
)
from .repository_annotations_rdfa_rdfa_rich_snippets_application_physical_device_tags_item import (
    RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationPhysicalDeviceTagsItem,
)
from .repository_annotations_rdfa_rdfa_rich_snippets_application_platform_tags_item import (
    RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationPlatformTagsItem,
)
from .repository_annotations_rdfa_rdfa_rich_snippets_application_rank_data import (
    RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationRankData,
)
from .vending_consumer_proto_trusted_genome_annotation import VendingConsumerProtoTrustedGenomeAnnotation


class RepositoryAnnotationsRdfaRdfaRichSnippetsApplication(UniversalBaseModel):
    """
    This structure holds data for application information for rich snippets Next ID: 53
    """

    app_type_data: typing_extensions.Annotated[
        typing.Optional[RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationAppTypeData],
        FieldMetadata(alias="appTypeData"),
        pydantic.Field(alias="appTypeData"),
    ] = None
    application_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="applicationUrl"),
        pydantic.Field(alias="applicationUrl", description="Fields for internal use"),
    ] = None
    """
    Fields for internal use
    """

    breadcrumbs: typing.Optional[RepositoryAnnotationsRdfaBreadcrumbs] = None
    category: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Application information.
    """

    countries_supported: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="countriesSupported"),
        pydantic.Field(alias="countriesSupported", description="These are currently used only for Google Play."),
    ] = None
    """
    These are currently used only for Google Play.
    """

    country_prices: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationCountryPrice]],
        FieldMetadata(alias="countryPrices"),
        pydantic.Field(alias="countryPrices"),
    ] = None
    currency: typing.Optional[str] = None
    description: typing.Optional[str] = None
    dev_console_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="devConsoleId"),
        pydantic.Field(
            alias="devConsoleId",
            description="Developer console ID of the app if it exists. The ID is available for an app registered to Google Developers Console, not Play Developer Console.",
        ),
    ] = None
    """
    Developer console ID of the app if it exists. The ID is available for an app registered to Google Developers Console, not Play Developer Console.
    """

    extracted_icon_color: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="extractedIconColor"),
        pydantic.Field(
            alias="extractedIconColor",
            description="Top 1 of extracted icon colors. We keep this field for backward compatibility.",
        ),
    ] = None
    """
    Top 1 of extracted icon colors. We keep this field for backward compatibility.
    """

    extracted_icon_colors: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="extractedIconColors"),
        pydantic.Field(
            alias="extractedIconColors",
            description="Top 10 of extracted icon colors. r = (rgb >> 16) & 0xff; g = (rgb >> 8) & 0xff; b = rgb & 0xff;",
        ),
    ] = None
    """
    Top 10 of extracted icon colors. r = (rgb >> 16) & 0xff; g = (rgb >> 8) & 0xff; b = rgb & 0xff;
    """

    filtering_tag: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="filteringTag"),
        pydantic.Field(
            alias="filteringTag", description='Tags to be indexed for filtering, e.g. "ft_popular_score_gt_1m".'
        ),
    ] = None
    """
    Tags to be indexed for filtering, e.g. "ft_popular_score_gt_1m".
    """

    genre: typing.Optional[typing.List[str]] = None
    has_editors_choice_badge: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasEditorsChoiceBadge"),
        pydantic.Field(alias="hasEditorsChoiceBadge", description="Whether the app has editors choice tag"),
    ] = None
    """
    Whether the app has editors choice tag
    """

    icon_url_href: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="iconUrlHref"),
        pydantic.Field(alias="iconUrlHref", description="Icon and Screenshots"),
    ] = None
    """
    Icon and Screenshots
    """

    icon_url_thumbnail: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="iconUrlThumbnail"), pydantic.Field(alias="iconUrlThumbnail")
    ] = None
    image_data: typing_extensions.Annotated[
        typing.Optional[QualityCalypsoAppsUniversalImageData],
        FieldMetadata(alias="imageData"),
        pydantic.Field(
            alias="imageData",
            description="Copied from google3/contentads/shared/boulder/mobile-app-data-image-data.proto.",
        ),
    ] = None
    """
    Copied from google3/contentads/shared/boulder/mobile-app-data-image-data.proto.
    """

    in_app_purchase: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inAppPurchase"),
        pydantic.Field(alias="inAppPurchase", description="Whether the app offers in-app purchase."),
    ] = None
    """
    Whether the app offers in-app purchase.
    """

    is_default_lang_locale: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDefaultLangLocale"),
        pydantic.Field(
            alias="isDefaultLangLocale",
            description="Indicates if the localized data comes from default locale. This is needed because the default localized data does not specify its locale. If this is true, lang_locale may not be the correct locale and should be ignored.",
        ),
    ] = None
    """
    Indicates if the localized data comes from default locale. This is needed because the default localized data does not specify its locale. If this is true, lang_locale may not be the correct locale and should be ignored.
    """

    lang_locale: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="langLocale"),
        pydantic.Field(
            alias="langLocale", description="locale for the localized data, such as name, description and screenshots"
        ),
    ] = None
    """
    locale for the localized data, such as name, description and screenshots
    """

    last_updated: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastUpdated"), pydantic.Field(alias="lastUpdated")
    ] = None
    live_op_details: typing_extensions.Annotated[
        typing.Optional[QualityCalypsoAppsUniversalAuLiveOpsDetailInfo],
        FieldMetadata(alias="liveOpDetails"),
        pydantic.Field(alias="liveOpDetails", description="Unified proto for android LiveOps and iOS LiveEvents."),
    ] = None
    """
    Unified proto for android LiveOps and iOS LiveEvents.
    """

    localized_trusted_genome: typing_extensions.Annotated[
        typing.Optional[RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationLocalizedTrustedGenome],
        FieldMetadata(alias="localizedTrustedGenome"),
        pydantic.Field(alias="localizedTrustedGenome"),
    ] = None
    marketplace: typing.Optional[str] = pydantic.Field(default=None)
    """
    Market Android or itunes
    """

    name: typing.Optional[str] = None
    num_downloads: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="numDownloads"), pydantic.Field(alias="numDownloads")
    ] = None
    operating_systems: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="operatingSystems"),
        pydantic.Field(
            alias="operatingSystems",
            description="See google3/quality/richsnippets/schema/data/operating_systems_rules.txt for possible values.",
        ),
    ] = None
    """
    See google3/quality/richsnippets/schema/data/operating_systems_rules.txt for possible values.
    """

    optional_result: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="optionalResult"),
        pydantic.Field(alias="optionalResult", description="Whether this App is optional result for Grid UI."),
    ] = None
    """
    Whether this App is optional result for Grid UI.
    """

    original_rating: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="originalRating"), pydantic.Field(alias="originalRating")
    ] = None
    physical_device_tags: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationPhysicalDeviceTagsItem]],
        FieldMetadata(alias="physicalDeviceTags"),
        pydantic.Field(alias="physicalDeviceTags"),
    ] = None
    platform_tags: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationPlatformTagsItem]],
        FieldMetadata(alias="platformTags"),
        pydantic.Field(alias="platformTags"),
    ] = None
    popular_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="popularScore"), pydantic.Field(alias="popularScore")
    ] = None
    price: typing.Optional[str] = pydantic.Field(default=None)
    """
    Price
    """

    rank_data: typing_extensions.Annotated[
        typing.Optional[RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationRankData],
        FieldMetadata(alias="rankData"),
        pydantic.Field(alias="rankData"),
    ] = None
    rating: typing.Optional[str] = pydantic.Field(default=None)
    """
    Ratings and reviews Either for this version only or for all versions to be displayed.
    """

    rating_count: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ratingCount"), pydantic.Field(alias="ratingCount")
    ] = None
    release_date: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="releaseDate"), pydantic.Field(alias="releaseDate")
    ] = None
    review_author: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="reviewAuthor"), pydantic.Field(alias="reviewAuthor")
    ] = None
    review_count: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="reviewCount"), pydantic.Field(alias="reviewCount")
    ] = None
    screen_url_href: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="screenUrlHref"),
        pydantic.Field(
            alias="screenUrlHref", description="TODO(b/260128276) deprecate this field in favor of image_data."
        ),
    ] = None
    """
    TODO(b/260128276) deprecate this field in favor of image_data.
    """

    screen_url_thumbnail: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="screenUrlThumbnail"),
        pydantic.Field(alias="screenUrlThumbnail"),
    ] = None
    size: typing.Optional[str] = pydantic.Field(default=None)
    """
    bytes or numeric with MB or GB
    """

    subcategory: typing.Optional[typing.List[str]] = None
    supports_android_tv: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsAndroidTv"),
        pydantic.Field(
            alias="supportsAndroidTv",
            description="Whether this App supports Android TV. Note that some App supports more than one platforms. So we would use boolean for a platform.",
        ),
    ] = None
    """
    Whether this App supports Android TV. Note that some App supports more than one platforms. So we would use boolean for a platform.
    """

    supports_chromecast: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsChromecast"),
        pydantic.Field(alias="supportsChromecast", description="Whether this App supports Google Cast."),
    ] = None
    """
    Whether this App supports Google Cast.
    """

    total_rating: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="totalRating"), pydantic.Field(alias="totalRating")
    ] = None
    total_rating_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalRatingCount"),
        pydantic.Field(
            alias="totalRatingCount", description="Rating_count including all versions of this application."
        ),
    ] = None
    """
    Rating_count including all versions of this application.
    """

    trusted_genome_data: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, VendingConsumerProtoTrustedGenomeAnnotation]],
        FieldMetadata(alias="trustedGenomeData"),
        pydantic.Field(
            alias="trustedGenomeData",
            description="Trusted Genome data with categorical app information key: locale (e.g. en, en_US)",
        ),
    ] = None
    """
    Trusted Genome data with categorical app information key: locale (e.g. en, en_US)
    """

    vendor: typing.Optional[str] = pydantic.Field(default=None)
    """
    Vendor
    """

    vendor_canonical_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="vendorCanonicalUrl"), pydantic.Field(alias="vendorCanonicalUrl")
    ] = None
    vendor_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="vendorUrl"), pydantic.Field(alias="vendorUrl")
    ] = None
    version: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

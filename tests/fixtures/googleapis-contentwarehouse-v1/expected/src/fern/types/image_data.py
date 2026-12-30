

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .commerce_datastore_image_deep_tags import CommerceDatastoreImageDeepTags
from .content_aware_crops_indexing import ContentAwareCropsIndexing
from .corpus_selection_info import CorpusSelectionInfo
from .deep_crop_indexing import DeepCropIndexing
from .face_indexing import FaceIndexing
from .image_content_flow_proto_prod import ImageContentFlowProtoProd
from .image_content_query_boost import ImageContentQueryBoost
from .image_data_file_format import ImageDataFileFormat
from .image_data_licensed_web_images_opt_in_state import ImageDataLicensedWebImagesOptInState
from .image_data_multibang_entities import ImageDataMultibangEntities
from .image_data_no_index_reason_item import ImageDataNoIndexReasonItem
from .image_data_thumbnail import ImageDataThumbnail
from .image_data_vertical_indexing_info_image import ImageDataVerticalIndexingInfoImage
from .image_exact_boost import ImageExactBoost
from .image_exif_image_embedded_metadata import ImageExifImageEmbeddedMetadata
from .image_monetization_featured_image_properties import ImageMonetizationFeaturedImageProperties
from .image_regions_image_regions import ImageRegionsImageRegions
from .image_repository_animated_image_perdoc_data import ImageRepositoryAnimatedImagePerdocData
from .image_repository_deep_image_engagingness_output import ImageRepositoryDeepImageEngagingnessOutput
from .image_repository_nima_output import ImageRepositoryNimaOutput
from .image_repository_shopping_product_information import ImageRepositoryShoppingProductInformation
from .image_safesearch_content_brain_porn_annotation import ImageSafesearchContentBrainPornAnnotation
from .image_search_image_license_info import ImageSearchImageLicenseInfo
from .image_understanding_indexing_annotation_group import ImageUnderstandingIndexingAnnotationGroup
from .lens_discovery_style_aesthetics_score_signals import LensDiscoveryStyleAestheticsScoreSignals
from .lens_discovery_style_person_attributes import LensDiscoveryStylePersonAttributes
from .lens_discovery_style_person_detection_signals import LensDiscoveryStylePersonDetectionSignals
from .lens_discovery_style_style_image_type_signals import LensDiscoveryStyleStyleImageTypeSignals
from .ocr_photo_text_box import OcrPhotoTextBox
from .photos_image_metadata import PhotosImageMetadata
from .porn_flag_data import PornFlagData
from .precomputed_restricts import PrecomputedRestricts
from .quality_orbit_orbit_image_intents import QualityOrbitOrbitImageIntents
from .smeared_web_landing_page_entry import SmearedWebLandingPageEntry


class ImageData(UniversalBaseModel):
    """
    This defines the per-doc data which is extracted from thumbnails and propagated over to indexing. It contains all information that can be used for restricts. Next tag id: 132
    """

    adaboost_image_feature_porn: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="adaboostImageFeaturePorn"),
        pydantic.Field(
            alias="adaboostImageFeaturePorn",
            description="Warning: adaboost_image_feature_porn* and imageFeaturePorn fields are DEPRECATED in favor of brain_porn_scores. Please do not use them. Contact safesearch@ for transition advice.",
        ),
    ] = None
    """
    Warning: adaboost_image_feature_porn* and imageFeaturePorn fields are DEPRECATED in favor of brain_porn_scores. Please do not use them. Contact safesearch@ for transition advice.
    """

    adaboost_image_feature_porn_minor_version: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="adaboostImageFeaturePornMinorVersion"),
        pydantic.Field(alias="adaboostImageFeaturePornMinorVersion"),
    ] = None
    adaboost_image_feature_porn_version: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="adaboostImageFeaturePornVersion"),
        pydantic.Field(alias="adaboostImageFeaturePornVersion"),
    ] = None
    animated_image_data: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryAnimatedImagePerdocData],
        FieldMetadata(alias="animatedImageData"),
        pydantic.Field(
            alias="animatedImageData",
            description="Present for animated images only: additional animatated image perdoc data.",
        ),
    ] = None
    """
    Present for animated images only: additional animatated image perdoc data.
    """

    brain_porn_scores: typing_extensions.Annotated[
        typing.Optional[ImageSafesearchContentBrainPornAnnotation],
        FieldMetadata(alias="brainPornScores"),
        pydantic.Field(
            alias="brainPornScores",
            description="A [0..1] SafeSearch scores based on image pixels, using Google Brain: porn, csai, violence, medical, and spoof. For porn only, if available prefer final_porn_score as it should be more precise than brain_porn_scores.porn_score.",
        ),
    ] = None
    """
    A [0..1] SafeSearch scores based on image pixels, using Google Brain: porn, csai, violence, medical, and spoof. For porn only, if available prefer final_porn_score as it should be more precise than brain_porn_scores.porn_score.
    """

    brain_porn_scores_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="brainPornScoresVersion"),
        pydantic.Field(
            alias="brainPornScoresVersion",
            description="A string that indicates the version of SafeSearch classifier used to compute brain_porn_scores.",
        ),
    ] = None
    """
    A string that indicates the version of SafeSearch classifier used to compute brain_porn_scores.
    """

    canonical_docid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="canonicalDocid"),
        pydantic.Field(
            alias="canonicalDocid",
            description="This is the image docid used in image search. For ImageData protos coming from Alexandria/Freshdocs, this is a 'required' field that MUST be populated.",
        ),
    ] = None
    """
    This is the image docid used in image search. For ImageData protos coming from Alexandria/Freshdocs, this is a 'required' field that MUST be populated.
    """

    click_magnet_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="clickMagnetScore"),
        pydantic.Field(
            alias="clickMagnetScore",
            description="A score in (0, 1] to indicate how likely this image is considered as a click magnet based on clicks received from bad queries.",
        ),
    ] = None
    """
    A score in (0, 1] to indicate how likely this image is considered as a click magnet based on clicks received from bad queries.
    """

    clipart_detector_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="clipartDetectorScore"),
        pydantic.Field(alias="clipartDetectorScore", description="Image content based classifier scores."),
    ] = None
    """
    Image content based classifier scores.
    """

    clipart_detector_version: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="clipartDetectorVersion"),
        pydantic.Field(alias="clipartDetectorVersion"),
    ] = None
    cluster_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clusterId"),
        pydantic.Field(alias="clusterId", description="Superlabels generated cluster id."),
    ] = None
    """
    Superlabels generated cluster id.
    """

    codomain_strength: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="codomainStrength"),
        pydantic.Field(
            alias="codomainStrength",
            description="Like is_visible, this is a property of the (web-doc, img_url) pair not just the image. A high codomain_strength indicates high confidence based on collected stats that the image is hosted on a companion domain. If not enough stats are available for codomain strength, this field may be absent in ImageData, and hence the CompositeDoc. Do not place negative values here. Permitted values range between 0 and image_quality_codomain::kMaxCodomainStrength defined in //image/quality/codomain/codomain-stats-utils.h.",
        ),
    ] = None
    """
    Like is_visible, this is a property of the (web-doc, img_url) pair not just the image. A high codomain_strength indicates high confidence based on collected stats that the image is hosted on a companion domain. If not enough stats are available for codomain strength, this field may be absent in ImageData, and hence the CompositeDoc. Do not place negative values here. Permitted values range between 0 and image_quality_codomain::kMaxCodomainStrength defined in //image/quality/codomain/codomain-stats-utils.h.
    """

    color_score: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="colorScore"),
        pydantic.Field(
            alias="colorScore",
            description="Colorness scores for the image. Each score represents the amount of a particular color in the image. At the current time, there are 12 colors, so there should always be 0 or 12 values in this array. The 12 colors are black, blue, brown, gray, green, orange, pink, purple, red, teal, white, yellow. The convention is that the scores are stored in alphabetical order, so the first score is black, and the last score is yellow.",
        ),
    ] = None
    """
    Colorness scores for the image. Each score represents the amount of a particular color in the image. At the current time, there are 12 colors, so there should always be 0 or 12 values in this array. The 12 colors are black, blue, brown, gray, green, orange, pink, purple, red, teal, white, yellow. The convention is that the scores are stored in alphabetical order, so the first score is black, and the last score is yellow.
    """

    color_score_version: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="colorScoreVersion"), pydantic.Field(alias="colorScoreVersion")
    ] = None
    colored_pixels_frac: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="coloredPixelsFrac"),
        pydantic.Field(
            alias="coloredPixelsFrac",
            description="Fraction of the image that contains pixels over a certain saturation threshold: can be used to determine if the image is grayscale or not.",
        ),
    ] = None
    """
    Fraction of the image that contains pixels over a certain saturation threshold: can be used to determine if the image is grayscale or not.
    """

    content_first_crawl_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contentFirstCrawlTime"),
        pydantic.Field(
            alias="contentFirstCrawlTime",
            description="Earliest known crawl time among all neardups of this image (go/imagecontentage).",
        ),
    ] = None
    """
    Earliest known crawl time among all neardups of this image (go/imagecontentage).
    """

    corpus_selection_info: typing_extensions.Annotated[
        typing.Optional[typing.List[CorpusSelectionInfo]],
        FieldMetadata(alias="corpusSelectionInfo"),
        pydantic.Field(
            alias="corpusSelectionInfo", description="Corpus scoring info for images indexed through Amarna."
        ),
    ] = None
    """
    Corpus scoring info for images indexed through Amarna.
    """

    crops: typing.Optional[ContentAwareCropsIndexing] = pydantic.Field(default=None)
    """
    The content-aware cropping information.
    """

    deep_crop: typing_extensions.Annotated[
        typing.Optional[DeepCropIndexing],
        FieldMetadata(alias="deepCrop"),
        pydantic.Field(
            alias="deepCrop", description="DeepCrop based cropping information. See go/creatism/deepcrop for details."
        ),
    ] = None
    """
    DeepCrop based cropping information. See go/creatism/deepcrop for details.
    """

    deep_image_engagingness: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryDeepImageEngagingnessOutput],
        FieldMetadata(alias="deepImageEngagingness"),
        pydantic.Field(alias="deepImageEngagingness", description="Productionized Deep Image Engagingness score."),
    ] = None
    """
    Productionized Deep Image Engagingness score.
    """

    deep_tags: typing_extensions.Annotated[
        typing.Optional[CommerceDatastoreImageDeepTags],
        FieldMetadata(alias="deepTags"),
        pydantic.Field(alias="deepTags", description="VSS generated deep tags for shopping images."),
    ] = None
    """
    VSS generated deep tags for shopping images.
    """

    docid: typing.Optional[str] = pydantic.Field(default=None)
    """
    fingerprint(non-canonicalized absolute image url) This is *not* the image docid. Use canonical_docid instead. For ImageData protos coming from Alexandria/Freshdocs, this is a 'required' field that MUST be populated. But once again, this is very likely NOT something you need. Use canonical_docid instead.
    """

    embedded_metadata: typing_extensions.Annotated[
        typing.Optional[ImageExifImageEmbeddedMetadata],
        FieldMetadata(alias="embeddedMetadata"),
        pydantic.Field(alias="embeddedMetadata", description="the EXIF/IPTC metadata"),
    ] = None
    """
    the EXIF/IPTC metadata
    """

    expiration_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="expirationTimestamp"),
        pydantic.Field(
            alias="expirationTimestamp",
            description="The thumbnail is guaranteed to be kept in the serving system until the expiration timestamp has passed, in microseconds.",
        ),
    ] = None
    """
    The thumbnail is guaranteed to be kept in the serving system until the expiration timestamp has passed, in microseconds.
    """

    extended_exif: typing_extensions.Annotated[
        typing.Optional[PhotosImageMetadata],
        FieldMetadata(alias="extendedExif"),
        pydantic.Field(
            alias="extendedExif",
            description="The EXIF generated by photos backend team's (more specifically FIFE's) thumbnailer library. This exif model is more comprehensive since a dedicated team is constantly improving it and adding new fields over time. This is currently populated by moonshine for selected corpora.",
        ),
    ] = None
    """
    The EXIF generated by photos backend team's (more specifically FIFE's) thumbnailer library. This exif model is more comprehensive since a dedicated team is constantly improving it and adding new fields over time. This is currently populated by moonshine for selected corpora.
    """

    featured_image_prop: typing_extensions.Annotated[
        typing.Optional[ImageMonetizationFeaturedImageProperties],
        FieldMetadata(alias="featuredImageProp"),
        pydantic.Field(
            alias="featuredImageProp",
            description="Properties used in featured imagesearch project. inspiration_score indicates how well an image is related to products, or how inspirational it is.",
        ),
    ] = None
    """
    Properties used in featured imagesearch project. inspiration_score indicates how well an image is related to products, or how inspirational it is.
    """

    file_format: typing_extensions.Annotated[
        typing.Optional[ImageDataFileFormat],
        FieldMetadata(alias="fileFormat"),
        pydantic.Field(alias="fileFormat", description="True file format (not extension)."),
    ] = None
    """
    True file format (not extension).
    """

    final_porn_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="finalPornScore"),
        pydantic.Field(
            alias="finalPornScore",
            description="A [0..1] porn score based on some image-level features (like content score, referrer statistics, navboost queries, etc.). See class RiflePornScorer for more details.",
        ),
    ] = None
    """
    A [0..1] porn score based on some image-level features (like content score, referrer statistics, navboost queries, etc.). See class RiflePornScorer for more details.
    """

    final_porn_score_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="finalPornScoreVersion"),
        pydantic.Field(
            alias="finalPornScoreVersion",
            description="A string that indicates the version of SafeSearch classifier used to compute final_porn_score.",
        ),
    ] = None
    """
    A string that indicates the version of SafeSearch classifier used to compute final_porn_score.
    """

    first_crawl_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="firstCrawlTime"),
        pydantic.Field(
            alias="firstCrawlTime",
            description="Earliest known timestamp about this image. Today, this is the timestamp when the content key was generated for this image. The time is in seconds.",
        ),
    ] = None
    """
    Earliest known timestamp about this image. Today, this is the timestamp when the content key was generated for this image. The time is in seconds.
    """

    first_time_seen_on_doc_sec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="firstTimeSeenOnDocSec"),
        pydantic.Field(
            alias="firstTimeSeenOnDocSec",
            description="The first time this image URL was seen on the containing web page. Only set during web indexing.",
        ),
    ] = None
    """
    The first time this image URL was seen on the containing web page. Only set during web indexing.
    """

    flags: typing.Optional[int] = pydantic.Field(default=None)
    """
    Use image_perdoc.h to read/write 'flags'.
    """

    flow_output: typing_extensions.Annotated[
        typing.Optional[ImageContentFlowProtoProd],
        FieldMetadata(alias="flowOutput"),
        pydantic.Field(
            alias="flowOutput",
            description="The output of various features generated by the Flow framework, most importantly data from Starburst (go/starburst). Do NOT interact with the internals of this proto since they may change over time. Instead, use the existing interfaces that consume FlowProtoProd's directly, e.g., image/mustang/content/image_content_distance.h For more info, please contact image-content-core@.",
        ),
    ] = None
    """
    The output of various features generated by the Flow framework, most importantly data from Starburst (go/starburst). Do NOT interact with the internals of this proto since they may change over time. Instead, use the existing interfaces that consume FlowProtoProd's directly, e.g., image/mustang/content/image_content_distance.h For more info, please contact image-content-core@.
    """

    h2c: typing.Optional[float] = None
    h2i: typing.Optional[float] = pydantic.Field(default=None)
    """
    'Hovers to Impressions' and 'Hovers to Clicks' ratios for an image. These are considered Search CPS Personal Data due to concerns that they may be used to reidentify or confirm the presence of specific singleton (unique) queries.
    """

    hate_logo_detection: typing_extensions.Annotated[
        typing.Optional[ImageUnderstandingIndexingAnnotationGroup],
        FieldMetadata(alias="hateLogoDetection"),
        pydantic.Field(
            alias="hateLogoDetection", description="Hate logo detections from the VSS logo_recognition module."
        ),
    ] = None
    """
    Hate logo detections from the VSS logo_recognition module.
    """

    height: typing.Optional[int] = pydantic.Field(default=None)
    """
    Height
    """

    image_content_query_boost: typing_extensions.Annotated[
        typing.Optional[ImageContentQueryBoost],
        FieldMetadata(alias="imageContentQueryBoost"),
        pydantic.Field(
            alias="imageContentQueryBoost",
            description="Image Content Scored per query boosts. Currently this is filled by the pamir algorithm and populates the pamir_section.",
        ),
    ] = None
    """
    Image Content Scored per query boosts. Currently this is filled by the pamir algorithm and populates the pamir_section.
    """

    image_exact_boost: typing_extensions.Annotated[
        typing.Optional[ImageExactBoost],
        FieldMetadata(alias="imageExactBoost"),
        pydantic.Field(
            alias="imageExactBoost",
            description="A set of query fingerprints and confidence scores. There queries are supposed to be relevant to the image with high confidence.",
        ),
    ] = None
    """
    A set of query fingerprints and confidence scores. There queries are supposed to be relevant to the image with high confidence.
    """

    image_license_info: typing_extensions.Annotated[
        typing.Optional[ImageSearchImageLicenseInfo],
        FieldMetadata(alias="imageLicenseInfo"),
        pydantic.Field(
            alias="imageLicenseInfo",
            description="Indicates license info of this image, which will tell image search users how to use this image legally.",
        ),
    ] = None
    """
    Indicates license info of this image, which will tell image search users how to use this image legally.
    """

    image_regions: typing_extensions.Annotated[
        typing.Optional[ImageRegionsImageRegions],
        FieldMetadata(alias="imageRegions"),
        pydantic.Field(
            alias="imageRegions",
            description="Regions detected within the image (go/images-region-search-edd). Regions contain bounding boxes circumscribing objects of interest in the image, along with object labels. Regions may overlap.",
        ),
    ] = None
    """
    Regions detected within the image (go/images-region-search-edd). Regions contain bounding boxes circumscribing objects of interest in the image, along with object labels. Regions may overlap.
    """

    imagerank: typing.Optional[int] = None
    indexed_verticals: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageDataVerticalIndexingInfoImage]],
        FieldMetadata(alias="indexedVerticals"),
        pydantic.Field(
            alias="indexedVerticals",
            description="Vertical indexing information for the document and associated image outlinks.",
        ),
    ] = None
    """
    Vertical indexing information for the document and associated image outlinks.
    """

    is_iip_in_scope: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isIipInScope"),
        pydantic.Field(
            alias="isIipInScope",
            description="IIP in scope signal (go/iip). Set to true if the image is annotated with any iip_in_scope entities (go/iukp-trust-v2).",
        ),
    ] = None
    """
    IIP in scope signal (go/iip). Set to true if the image is annotated with any iip_in_scope entities (go/iukp-trust-v2).
    """

    is_indexed_by_imagesearch: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isIndexedByImagesearch"),
        pydantic.Field(
            alias="isIndexedByImagesearch",
            description="If this image was not selected for indexing by imagesearch, these fields say so and explain why.",
        ),
    ] = None
    """
    If this image was not selected for indexing by imagesearch, these fields say so and explain why.
    """

    is_multiframe: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isMultiframe"),
        pydantic.Field(
            alias="isMultiframe",
            description="True if the original image contains multiple frames (e.g., for animated or stereoscopic images).",
        ),
    ] = None
    """
    True if the original image contains multiple frames (e.g., for animated or stereoscopic images).
    """

    is_unwanted_content: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isUnwantedContent"),
        pydantic.Field(
            alias="isUnwantedContent",
            description="Field to indicate the image is unwanted for search index. The data is propagated from amarna to alexandria to be annotated in the cdoc. Refer to image/repository/proto/unwanted_content.proto for more info.",
        ),
    ] = None
    """
    Field to indicate the image is unwanted for search index. The data is propagated from amarna to alexandria to be annotated in the cdoc. Refer to image/repository/proto/unwanted_content.proto for more info.
    """

    is_visible: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isVisible"),
        pydantic.Field(
            alias="isVisible",
            description="True if the image is inlined on the page (typicially via ) or false if the image is linked to (via an href).",
        ),
    ] = None
    """
    True if the image is inlined on the page (typicially via ) or false if the image is linked to (via an href).
    """

    largest_face_frac: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="largestFaceFrac"),
        pydantic.Field(
            alias="largestFaceFrac",
            description="Fraction of image covered by the largest face (should match largestFaceFraction, but without scaling). In perdocs, is set only if numberFaces > 0.",
        ),
    ] = None
    """
    Fraction of image covered by the largest face (should match largestFaceFraction, but without scaling). In perdocs, is set only if numberFaces > 0.
    """

    largest_face_fraction: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="largestFaceFraction"),
        pydantic.Field(
            alias="largestFaceFraction",
            description="Fraction of image covered by the largest face, scaled by 1000. Warning: Is DEPRECATED in favor of largest_face_frac. Do not use.",
        ),
    ] = None
    """
    Fraction of image covered by the largest face, scaled by 1000. Warning: Is DEPRECATED in favor of largest_face_frac. Do not use.
    """

    last_crawl_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastCrawlTime"),
        pydantic.Field(
            alias="lastCrawlTime", description="Most recent timestamp in seconds when this URL was crawled."
        ),
    ] = None
    """
    Most recent timestamp in seconds when this URL was crawled.
    """

    licensed_web_images_opt_in_state: typing_extensions.Annotated[
        typing.Optional[ImageDataLicensedWebImagesOptInState],
        FieldMetadata(alias="licensedWebImagesOptInState"),
        pydantic.Field(
            alias="licensedWebImagesOptInState",
            description="Indicates the web-master opt-in state of this image, and will be used for Google products to decide usage rights like showing large previews.",
        ),
    ] = None
    """
    Indicates the web-master opt-in state of this image, and will be used for Google products to decide usage rights like showing large previews.
    """

    lineart_detector_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="lineartDetectorScore"),
        pydantic.Field(alias="lineartDetectorScore"),
    ] = None
    lineart_detector_version: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lineartDetectorVersion"),
        pydantic.Field(alias="lineartDetectorVersion"),
    ] = None
    linkinfo_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="linkinfoType"),
        pydantic.Field(
            alias="linkinfoType",
            description="Bitmask of LinkInfo enum in google3/indexing/converter/outlinks/linkinfo.h.",
        ),
    ] = None
    """
    Bitmask of LinkInfo enum in google3/indexing/converter/outlinks/linkinfo.h.
    """

    multibang_kg_entities: typing_extensions.Annotated[
        typing.Optional[ImageDataMultibangEntities],
        FieldMetadata(alias="multibangKgEntities"),
        pydantic.Field(alias="multibangKgEntities"),
    ] = None
    near_dup_features: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="nearDupFeatures"), pydantic.Field(alias="nearDupFeatures")
    ] = None
    near_dup_features_small: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="nearDupFeaturesSmall"),
        pydantic.Field(alias="nearDupFeaturesSmall"),
    ] = None
    near_dup_features_small_version: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="nearDupFeaturesSmallVersion"),
        pydantic.Field(
            alias="nearDupFeaturesSmallVersion",
            description="The following fields contain information about a smaller and less powerful version of the hash, needed for neardup retrieval. A compressed and an encoded version of the small hash are stored below. The smaller hash may have a few variants to increase recall. NOTE: This hash is generated by V2 hash computation. A compressed version of the small hash. Currently, a 4-byte fingerprint.",
        ),
    ] = None
    """
    The following fields contain information about a smaller and less powerful version of the hash, needed for neardup retrieval. A compressed and an encoded version of the small hash are stored below. The smaller hash may have a few variants to increase recall. NOTE: This hash is generated by V2 hash computation. A compressed version of the small hash. Currently, a 4-byte fingerprint.
    """

    near_dup_features_version: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="nearDupFeaturesVersion"),
        pydantic.Field(
            alias="nearDupFeaturesVersion",
            description="Image content derived data used for finding image near dups. NOTE: This hash is generated by V1 hash computation.",
        ),
    ] = None
    """
    Image content derived data used for finding image near dups. NOTE: This hash is generated by V1 hash computation.
    """

    nima_ava: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryNimaOutput],
        FieldMetadata(alias="nimaAva"),
        pydantic.Field(
            alias="nimaAva",
            description="Productionized Nima AVA score. Both this field and nima_vq were added on the top of nima_ava_score and nima_vq_score because the signals are already integrated with Batch Amarna in image/repository/schema/global_output_tags.h using NimaOutput.",
        ),
    ] = None
    """
    Productionized Nima AVA score. Both this field and nima_vq were added on the top of nima_ava_score and nima_vq_score because the signals are already integrated with Batch Amarna in image/repository/schema/global_output_tags.h using NimaOutput.
    """

    nima_vq: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryNimaOutput],
        FieldMetadata(alias="nimaVq"),
        pydantic.Field(alias="nimaVq", description="Productionized Nima VQ score."),
    ] = None
    """
    Productionized Nima VQ score.
    """

    no_index_reason: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageDataNoIndexReasonItem]],
        FieldMetadata(alias="noIndexReason"),
        pydantic.Field(alias="noIndexReason"),
    ] = None
    number_faces: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numberFaces"),
        pydantic.Field(alias="numberFaces", description="Number of faces detected in the image"),
    ] = None
    """
    Number of faces detected in the image
    """

    ocr_goodoc: typing_extensions.Annotated[
        typing.Optional["GoodocDocument"],
        FieldMetadata(alias="ocrGoodoc"),
        pydantic.Field(
            alias="ocrGoodoc", description="Pruned OCR Goodoc see vss_aksara_ocr_util.h for the fields copied."
        ),
    ] = None
    """
    Pruned OCR Goodoc see vss_aksara_ocr_util.h for the fields copied.
    """

    ocr_taser: typing_extensions.Annotated[
        typing.Optional["GoodocDocument"],
        FieldMetadata(alias="ocrTaser"),
        pydantic.Field(alias="ocrTaser", description="Ocr detected by ocr_taser module."),
    ] = None
    """
    Ocr detected by ocr_taser module.
    """

    ocr_textboxes: typing_extensions.Annotated[
        typing.Optional[typing.List[OcrPhotoTextBox]],
        FieldMetadata(alias="ocrTextboxes"),
        pydantic.Field(alias="ocrTextboxes", description="Text lines detected by OCR engine."),
    ] = None
    """
    Text lines detected by OCR engine.
    """

    on_page_alternate_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="onPageAlternateUrl"),
        pydantic.Field(
            alias="onPageAlternateUrl",
            description="For an image not explicitly visible on this page, the following url is the one which most closely matches it.",
        ),
    ] = None
    """
    For an image not explicitly visible on this page, the following url is the one which most closely matches it.
    """

    orbit_intents: typing_extensions.Annotated[
        typing.Optional[QualityOrbitOrbitImageIntents],
        FieldMetadata(alias="orbitIntents"),
        pydantic.Field(alias="orbitIntents", description="Orbit intents. More details on go/orbit-in-image-indexing."),
    ] = None
    """
    Orbit intents. More details on go/orbit-in-image-indexing.
    """

    packed_full_face_info: typing_extensions.Annotated[
        typing.Optional[FaceIndexing],
        FieldMetadata(alias="packedFullFaceInfo"),
        pydantic.Field(
            alias="packedFullFaceInfo",
            description="Encodes face number and largest face frac into a small package for storage in mustang. This is calculated directly from FaceDetectionResult.",
        ),
    ] = None
    """
    Encodes face number and largest face frac into a small package for storage in mustang. This is calculated directly from FaceDetectionResult.
    """

    person_attributes: typing_extensions.Annotated[
        typing.Optional[LensDiscoveryStylePersonAttributes],
        FieldMetadata(alias="personAttributes"),
        pydantic.Field(
            alias="personAttributes",
            description="Contains person attributes from the LookNet-Person model and the Style AI Iconic Person Scorer for the most iconic person in a style image.",
        ),
    ] = None
    """
    Contains person attributes from the LookNet-Person model and the Style AI Iconic Person Scorer for the most iconic person in a style image.
    """

    person_detection_signals: typing_extensions.Annotated[
        typing.Optional[LensDiscoveryStylePersonDetectionSignals],
        FieldMetadata(alias="personDetectionSignals"),
        pydantic.Field(alias="personDetectionSignals", description="Contains person detection result."),
    ] = None
    """
    Contains person detection result.
    """

    photo_detector_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="photoDetectorScore"), pydantic.Field(alias="photoDetectorScore")
    ] = None
    photo_detector_version: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="photoDetectorVersion"), pydantic.Field(alias="photoDetectorVersion")
    ] = None
    porn_flag_data: typing_extensions.Annotated[
        typing.Optional[PornFlagData],
        FieldMetadata(alias="pornFlagData"),
        pydantic.Field(alias="pornFlagData", description="Used by the segindexer for combined www+image indices."),
    ] = None
    """
    Used by the segindexer for combined www+image indices.
    """

    precomputed_restricts: typing_extensions.Annotated[
        typing.Optional[PrecomputedRestricts],
        FieldMetadata(alias="precomputedRestricts"),
        pydantic.Field(alias="precomputedRestricts", description="Restricts computed before building a Mustang index."),
    ] = None
    """
    Restricts computed before building a Mustang index.
    """

    rank_in_neardup_cluster: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="rankInNeardupCluster"),
        pydantic.Field(
            alias="rankInNeardupCluster",
            description="Rank in near-dup cluster (go/image-rank-in-neardup-cluster). The rank is 1-indexed: rank 1 is the best.",
        ),
    ] = None
    """
    Rank in near-dup cluster (go/image-rank-in-neardup-cluster). The rank is 1-indexed: rank 1 is the best.
    """

    restrict_strings: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="restrictStrings"),
        pydantic.Field(
            alias="restrictStrings",
            description="A string representation of all the restricts associated with this image.",
        ),
    ] = None
    """
    A string representation of all the restricts associated with this image.
    """

    roboted_agents: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="robotedAgents"),
        pydantic.Field(
            alias="robotedAgents",
            description="CSV list of user agents for which this image should be considered roboted. Note: All images are crawled using googlebot-images, this exists for clients that require additional restrictions beyond googlebot-images such as news.",
        ),
    ] = None
    """
    CSV list of user agents for which this image should be considered roboted. Note: All images are crawled using googlebot-images, this exists for clients that require additional restrictions beyond googlebot-images such as news.
    """

    shopping_product_information: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryShoppingProductInformation],
        FieldMetadata(alias="shoppingProductInformation"),
        pydantic.Field(
            alias="shoppingProductInformation",
            description="The Shoppable Images product information to be annotated in the Cdoc. All fields will be populated except the product location bounding box.",
        ),
    ] = None
    """
    The Shoppable Images product information to be annotated in the Cdoc. All fields will be populated except the product location bounding box.
    """

    size: typing.Optional[int] = pydantic.Field(default=None)
    """
    Size in bytes of original (non-thumbnail)
    """

    smeared_top_web_landing_page_docids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="smearedTopWebLandingPageDocids"),
        pydantic.Field(
            alias="smearedTopWebLandingPageDocids",
            description="Web docids that correspond to high ranked smeared landing pages for this image. Used for conditional retrieval of actionable landing pages for image search.",
        ),
    ] = None
    """
    Web docids that correspond to high ranked smeared landing pages for this image. Used for conditional retrieval of actionable landing pages for image search.
    """

    smeared_top_web_landing_pages: typing_extensions.Annotated[
        typing.Optional[typing.List[SmearedWebLandingPageEntry]],
        FieldMetadata(alias="smearedTopWebLandingPages"),
        pydantic.Field(alias="smearedTopWebLandingPages"),
    ] = None
    style_aesthetics_score: typing_extensions.Annotated[
        typing.Optional[LensDiscoveryStyleAestheticsScoreSignals],
        FieldMetadata(alias="styleAestheticsScore"),
        pydantic.Field(alias="styleAestheticsScore", description="Aesthetics score of a style image."),
    ] = None
    """
    Aesthetics score of a style image.
    """

    style_image_type: typing_extensions.Annotated[
        typing.Optional[LensDiscoveryStyleStyleImageTypeSignals],
        FieldMetadata(alias="styleImageType"),
        pydantic.Field(
            alias="styleImageType", description="Prediction of a style image type: Stage, Stock, Street or Outfits."
        ),
    ] = None
    """
    Prediction of a style image type: Stage, Stock, Street or Outfits.
    """

    testing_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="testingScore"),
        pydantic.Field(
            alias="testingScore",
            description="This field is for testing purposes, more information in go/media-dirt-2022.",
        ),
    ] = None
    """
    This field is for testing purposes, more information in go/media-dirt-2022.
    """

    thumb_height: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="thumbHeight"), pydantic.Field(alias="thumbHeight")
    ] = None
    thumb_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="thumbSize"), pydantic.Field(alias="thumbSize")
    ] = None
    thumb_width: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="thumbWidth"),
        pydantic.Field(alias="thumbWidth", description="Thumbnail width."),
    ] = None
    """
    Thumbnail width.
    """

    thumbnail: typing.Optional[typing.List[ImageDataThumbnail]] = None
    unavailable_after_secs: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="unavailableAfterSecs"),
        pydantic.Field(
            alias="unavailableAfterSecs",
            description="Time in seconds since epoch after which this image should be considered unavailable.",
        ),
    ] = None
    """
    Time in seconds since epoch after which this image should be considered unavailable.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Canonicalized absolute image url.
    """

    white_background_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="whiteBackgroundScore"),
        pydantic.Field(alias="whiteBackgroundScore"),
    ] = None
    white_background_score_version: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="whiteBackgroundScoreVersion"),
        pydantic.Field(
            alias="whiteBackgroundScoreVersion",
            description="Image is likely an object on a white background (value on [0,1]).",
        ),
    ] = None
    """
    Image is likely an object on a white background (value on [0,1]).
    """

    width: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .goodoc_document import GoodocDocument

update_forward_refs(ImageData, GoodocDocument=GoodocDocument)

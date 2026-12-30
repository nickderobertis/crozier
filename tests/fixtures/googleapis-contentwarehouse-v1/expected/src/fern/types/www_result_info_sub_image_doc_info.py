

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_content_flow_proto_prod import ImageContentFlowProtoProd
from .www_result_info_sub_image_doc_info_best_thumbnail_type import WwwResultInfoSubImageDocInfoBestThumbnailType


class WwwResultInfoSubImageDocInfo(UniversalBaseModel):
    """
    The following message contains info of sub image docs, it is populated in query_state and consumed in web image boost twiddler: (go/WebImageBoostTwiddler). NextID: 26
    """

    additional_safesearch_signals: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="additionalSafesearchSignals"),
        pydantic.Field(alias="additionalSafesearchSignals"),
    ] = None
    best_thumbnail_type: typing_extensions.Annotated[
        typing.Optional[WwwResultInfoSubImageDocInfoBestThumbnailType],
        FieldMetadata(alias="bestThumbnailType"),
        pydantic.Field(alias="bestThumbnailType", description="The best thumbnail type is either 300K or 50K."),
    ] = None
    """
    The best thumbnail type is either 300K or 50K.
    """

    crops: typing.Optional[int] = None
    deep_crop_bytes: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deepCropBytes"),
        pydantic.Field(alias="deepCropBytes", description="Deepcrop thumbnail cropping hints."),
    ] = None
    """
    Deepcrop thumbnail cropping hints.
    """

    dime_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="dimeScore"),
        pydantic.Field(
            alias="dimeScore", description="EQ* v3: Deep Image Engagingness(DImE) go/deep-image-engagingness-slides"
        ),
    ] = None
    """
    EQ* v3: Deep Image Engagingness(DImE) go/deep-image-engagingness-slides
    """

    docid: typing.Optional[str] = None
    document_trust: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="documentTrust"), pydantic.Field(alias="documentTrust")
    ] = None
    eq_star: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="eqStar"),
        pydantic.Field(
            alias="eqStar",
            description="EQ* is a unified signal to capture the emotional quality (e.g. inspiration, lifestyle, context, etc.) of an image. For more information, please refer to go/image-inspiration-ranking-framework.",
        ),
    ] = None
    """
    EQ* is a unified signal to capture the emotional quality (e.g. inspiration, lifestyle, context, etc.) of an image. For more information, please refer to go/image-inspiration-ranking-framework.
    """

    est_relevance: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="estRelevance"),
        pydantic.Field(
            alias="estRelevance",
            description="Estimated Image Relevance ranging between 0.0 (Off-Topic) to 1.0 (Very Useful).",
        ),
    ] = None
    """
    Estimated Image Relevance ranging between 0.0 (Off-Topic) to 1.0 (Very Useful).
    """

    est_sigma_u: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="estSigmaU"),
        pydantic.Field(alias="estSigmaU", description="Estimated Sigma U calculated from U*."),
    ] = None
    """
    Estimated Sigma U calculated from U*.
    """

    flow_output: typing_extensions.Annotated[
        typing.Optional[ImageContentFlowProtoProd],
        FieldMetadata(alias="flowOutput"),
        pydantic.Field(alias="flowOutput"),
    ] = None
    height: typing.Optional[int] = None
    height50k: typing.Optional[int] = None
    human_model_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="humanModelScore"),
        pydantic.Field(
            alias="humanModelScore", description="DeepTags human model score. go/VisualShoppingImageAttributes"
        ),
    ] = None
    """
    DeepTags human model score. go/VisualShoppingImageAttributes
    """

    image_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="imageUrl"), pydantic.Field(alias="imageUrl")
    ] = None
    pamir_normalized_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pamirNormalizedScore"),
        pydantic.Field(alias="pamirNormalizedScore"),
    ] = None
    porn_signals: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pornSignals"),
        pydantic.Field(
            alias="pornSignals",
            description="Encoded Safe Search annotations of the image. See image/safesearch/overall/public/image_porn_attachments.h for decoding functions.",
        ),
    ] = None
    """
    Encoded Safe Search annotations of the image. See image/safesearch/overall/public/image_porn_attachments.h for decoding functions.
    """

    safe_for_universal: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="safeForUniversal"),
        pydantic.Field(
            alias="safeForUniversal",
            description="Result is not on the Images Universal blacklist. For more comprehensive filtering of IU images, including this bit, see superroot/impls/images/quality/safesearch/iu_inappropriate_filter_lib.h",
        ),
    ] = None
    """
    Result is not on the Images Universal blacklist. For more comprehensive filtering of IU images, including this bit, see superroot/impls/images/quality/safesearch/iu_inappropriate_filter_lib.h
    """

    salience: typing.Optional[float] = pydantic.Field(default=None)
    """
    Salient score, indicating how important an image is to the page it's on. Check go/salient-images-design-doc for details.
    """

    salient_color_info: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="salientColorInfo"),
        pydantic.Field(
            alias="salientColorInfo",
            description="4-bytes: (low order on the left) RRRRRRRR GGGGGGGG BBBBBBBB SS where R: 8-bits encoding color 'r' G: 8-bits encoding color 'g' B: 8-bits encoding color 'b' S: 2-bits encoding the color source - 00 = from color detection result - 01 = from cairo This field has the salient color information.",
        ),
    ] = None
    """
    4-bytes: (low order on the left) RRRRRRRR GGGGGGGG BBBBBBBB SS where R: 8-bits encoding color 'r' G: 8-bits encoding color 'g' B: 8-bits encoding color 'b' S: 2-bits encoding the color source - 00 = from color detection result - 01 = from cairo This field has the salient color information.
    """

    score: typing.Optional[float] = None
    tq_star: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="tqStar"),
        pydantic.Field(
            alias="tqStar",
            description="TQ* is a signal to capture the technical quality (e.g. exposure, sharpness, composition, etc.) of an image. For more information, please refer to go/tqstar.",
        ),
    ] = None
    """
    TQ* is a signal to capture the technical quality (e.g. exposure, sharpness, composition, etc.) of an image. For more information, please refer to go/tqstar.
    """

    trad_frac: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="tradFrac"), pydantic.Field(alias="tradFrac")
    ] = None
    width: typing.Optional[int] = None
    width50k: typing.Optional[int] = pydantic.Field(default=None)
    """
    Width and height of the AREA_50K thumbnail for this image.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

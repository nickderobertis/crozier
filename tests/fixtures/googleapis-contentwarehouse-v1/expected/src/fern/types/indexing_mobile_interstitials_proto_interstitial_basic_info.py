

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_box import HtmlrenderWebkitHeadlessProtoBox
from .indexing_mobile_interstitials_proto_interstitial_basic_info_content_type import (
    IndexingMobileInterstitialsProtoInterstitialBasicInfoContentType,
)
from .indexing_mobile_interstitials_proto_interstitial_basic_info_detection_mode import (
    IndexingMobileInterstitialsProtoInterstitialBasicInfoDetectionMode,
)
from .indexing_mobile_interstitials_proto_interstitial_basic_info_layout_type import (
    IndexingMobileInterstitialsProtoInterstitialBasicInfoLayoutType,
)


class IndexingMobileInterstitialsProtoInterstitialBasicInfo(UniversalBaseModel):
    """
    Basic interstitial info, shared by all layout types. This message can be used to quickly iterate through detected interstitials, if layout type specific details are not required. Note: this message stores info for one primary interstitial as detected by a particular layout codepath. Some codepaths, e.g. overlay interstitial detection, may find multiple interstitial candidates; such details can be found in codepath-specific messages below.
    """

    absolute_box: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoBox],
        FieldMetadata(alias="absoluteBox"),
        pydantic.Field(
            alias="absoluteBox", description="Stores the geometry of detected interstitial in absolute page pixels."
        ),
    ] = None
    """
    Stores the geometry of detected interstitial in absolute page pixels.
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[IndexingMobileInterstitialsProtoInterstitialBasicInfoContentType],
        FieldMetadata(alias="contentType"),
        pydantic.Field(alias="contentType"),
    ] = None
    detection_mode: typing_extensions.Annotated[
        typing.Optional[IndexingMobileInterstitialsProtoInterstitialBasicInfoDetectionMode],
        FieldMetadata(alias="detectionMode"),
        pydantic.Field(alias="detectionMode"),
    ] = None
    layout_type: typing_extensions.Annotated[
        typing.Optional[IndexingMobileInterstitialsProtoInterstitialBasicInfoLayoutType],
        FieldMetadata(alias="layoutType"),
        pydantic.Field(alias="layoutType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_web_kit_fetch_metadata_target_type import (
    HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType,
)


class HtmlrenderWebkitHeadlessProtoWebKitFetchMetadata(UniversalBaseModel):
    """
    WebkKitFetchMetadata holds additional webkit-specific information for a single resource fetch.
    """

    devtools_frame_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="devtoolsFrameId"),
        pydantic.Field(
            alias="devtoolsFrameId",
            description="Chromium DevTools frame ID of the frame that initiated this fetch. Only populated in the streaming render service with FETCH_MODE_CLIENT.",
        ),
    ] = None
    """
    Chromium DevTools frame ID of the frame that initiated this fetch. Only populated in the streaming render service with FETCH_MODE_CLIENT.
    """

    target_type: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType],
        FieldMetadata(alias="targetType"),
        pydantic.Field(alias="targetType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

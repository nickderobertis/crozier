

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_box import HtmlrenderWebkitHeadlessProtoBox
from .htmlrender_webkit_headless_proto_frame_resize_event_resize_type import (
    HtmlrenderWebkitHeadlessProtoFrameResizeEventResizeType,
)


class HtmlrenderWebkitHeadlessProtoFrameResizeEvent(UniversalBaseModel):
    """
    Event for frame resize. Currently we only record resize events caused by automatic frame expansion.
    """

    resize_type: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoFrameResizeEventResizeType],
        FieldMetadata(alias="resizeType"),
        pydantic.Field(alias="resizeType"),
    ] = None
    visible_rect_after_resize: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoBox],
        FieldMetadata(alias="visibleRectAfterResize"),
        pydantic.Field(alias="visibleRectAfterResize"),
    ] = None
    visible_rect_before_resize: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoBox],
        FieldMetadata(alias="visibleRectBeforeResize"),
        pydantic.Field(alias="visibleRectBeforeResize"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

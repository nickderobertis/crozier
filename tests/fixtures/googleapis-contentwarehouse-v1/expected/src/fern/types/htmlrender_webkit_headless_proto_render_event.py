

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_frame_resize_event import HtmlrenderWebkitHeadlessProtoFrameResizeEvent
from .htmlrender_webkit_headless_proto_initial_load_event import HtmlrenderWebkitHeadlessProtoInitialLoadEvent
from .htmlrender_webkit_headless_proto_modal_dialog_event import HtmlrenderWebkitHeadlessProtoModalDialogEvent
from .htmlrender_webkit_headless_proto_redirect_event import HtmlrenderWebkitHeadlessProtoRedirectEvent
from .htmlrender_webkit_headless_proto_window_open_event import HtmlrenderWebkitHeadlessProtoWindowOpenEvent


class HtmlrenderWebkitHeadlessProtoRenderEvent(UniversalBaseModel):
    frame_resize: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoFrameResizeEvent],
        FieldMetadata(alias="frameResize"),
        pydantic.Field(alias="frameResize"),
    ] = None
    initial_load: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoInitialLoadEvent],
        FieldMetadata(alias="initialLoad"),
        pydantic.Field(alias="initialLoad"),
    ] = None
    modal_dialog: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoModalDialogEvent],
        FieldMetadata(alias="modalDialog"),
        pydantic.Field(alias="modalDialog"),
    ] = None
    redirect: typing.Optional[HtmlrenderWebkitHeadlessProtoRedirectEvent] = None
    script_origin_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="scriptOriginUrl"),
        pydantic.Field(
            alias="scriptOriginUrl",
            description="The URL of the script which caused this event, if any. Analogous to origin_url in DOMTreeNode.",
        ),
    ] = None
    """
    The URL of the script which caused this event, if any. Analogous to origin_url in DOMTreeNode.
    """

    virtual_time_offset: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="virtualTimeOffset"),
        pydantic.Field(
            alias="virtualTimeOffset",
            description="Virtual time of the event, as an offset from the beginning of the render in seconds.",
        ),
    ] = None
    """
    Virtual time of the event, as an offset from the beginning of the render in seconds.
    """

    window_open: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoWindowOpenEvent],
        FieldMetadata(alias="windowOpen"),
        pydantic.Field(alias="windowOpen"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

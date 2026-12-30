

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class HtmlrenderWebkitHeadlessProtoWindowOpenEvent(UniversalBaseModel):
    """
    Corresponds to a call to window.open(). Note that a WindowOpenEvent will be present whether or not the call was successful.
    """

    allowed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not the window was allowed to be opened by the popup blocker. Unless user events are created with a render extension this should be false.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL for the new window. Note that this is the URL after it has been processed by WebKit, so, for example, relative links passed to window.create() will have been made absolute.
    """

    window_features: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="windowFeatures"),
        pydantic.Field(alias="windowFeatures", description="Window features passed to window.open()."),
    ] = None
    """
    Window features passed to window.open().
    """

    window_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="windowName"),
        pydantic.Field(
            alias="windowName",
            description='Window name passed to window.open(). If no name is provided this defaults to "_blank".',
        ),
    ] = None
    """
    Window name passed to window.open(). If no name is provided this defaults to "_blank".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

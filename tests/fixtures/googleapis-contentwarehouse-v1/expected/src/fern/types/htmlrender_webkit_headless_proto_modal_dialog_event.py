

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .htmlrender_webkit_headless_proto_modal_dialog_event_type import HtmlrenderWebkitHeadlessProtoModalDialogEventType


class HtmlrenderWebkitHeadlessProtoModalDialogEvent(UniversalBaseModel):
    """
    Event for a modal dialog created by one of window.confirm(), window.prompt(), or window.alert().
    """

    confirmed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether a confirm() or prompt() dialog was confirmed. Will not be present for an alert() dialog.
    """

    message: typing.Optional[str] = None
    result: typing.Optional[str] = pydantic.Field(default=None)
    """
    For a prompt() dialog, the result of the prompt. Will not be present for other types of dialogs. If confirmed == false and the prompt had a default value, result will contain the default value.
    """

    type: typing.Optional[HtmlrenderWebkitHeadlessProtoModalDialogEventType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

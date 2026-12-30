

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .social_common_formatting_style import SocialCommonFormattingStyle


class SocialCommonFormatting(UniversalBaseModel):
    """
    Formatting information for a segment.
    """

    bold: typing.Optional[bool] = None
    highlight: typing.Optional[bool] = pydantic.Field(default=None)
    """
    This indicates that the segment should be rendered as highlighted or visually emphasized.
    """

    italics: typing.Optional[bool] = None
    strikethrough: typing.Optional[bool] = None
    style: typing.Optional[SocialCommonFormattingStyle] = pydantic.Field(default=None)
    """
    If set, this indicates that the segment should be rendered with the specified style. The absence of an explicit style represents "no style", i.e. the segment can be rendered with the default style chosen by the application.
    """

    underline: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

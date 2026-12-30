

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .action import Action
from .background_colored_text import BackgroundColoredText
from .safe_html_proto import SafeHtmlProto


class Content(UniversalBaseModel):
    actions: typing.Optional[typing.List[Action]] = pydantic.Field(default=None)
    """
    [Optional] Actions for this card.
    """

    description: typing.Optional[SafeHtmlProto] = pydantic.Field(default=None)
    """
    [Optional] Description of the card.
    """

    subtitle: typing.Optional[BackgroundColoredText] = pydantic.Field(default=None)
    """
    [Optional] Subtitle of the card.
    """

    title: typing.Optional[BackgroundColoredText] = pydantic.Field(default=None)
    """
    [Optional] Title of the card.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

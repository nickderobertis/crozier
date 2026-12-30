

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ContentBlockOutput(UniversalBaseModel):
    """
    A block of content that can contain different types of content.
    """

    title: str
    contents: typing.List[typing.Dict[str, typing.Any]]
    allow_markdown: typing.Optional[bool] = None
    media_url: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

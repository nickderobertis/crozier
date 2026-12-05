

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UrlCitation(UniversalBaseModel):
    end_index: int = pydantic.Field()
    """
    The index of the last character of the URL citation in the message.
    """

    start_index: int = pydantic.Field()
    """
    The index of the first character of the URL citation in the message.
    """

    url: str = pydantic.Field()
    """
    The URL of the web resource.
    """

    title: str = pydantic.Field()
    """
    The title of the web resource.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

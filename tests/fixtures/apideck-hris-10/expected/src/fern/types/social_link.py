

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SocialLink(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier of the social link
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type of the social link, e.g. twitter
    """

    url: str = pydantic.Field()
    """
    URL of the social link, e.g. https://www.twitter.com/apideck
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

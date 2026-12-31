

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Maintainer(UniversalBaseModel):
    """
    Information about a bundle maintainer
    """

    name: str = pydantic.Field()
    """
    Name of the maintainer
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Email address of the maintainer
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL for the maintainer
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

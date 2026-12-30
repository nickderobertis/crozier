

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetMetatagsResponse(UniversalBaseModel):
    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The meta title tag for the URL.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The meta description tag for the URL.
    """

    image: typing.Optional[str] = pydantic.Field(default=None)
    """
    The OpenGraph image for the URL.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

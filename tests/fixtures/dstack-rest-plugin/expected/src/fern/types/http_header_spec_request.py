

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HttpHeaderSpecRequest(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    The name of the HTTP header
    """

    value: str = pydantic.Field()
    """
    The value of the HTTP header
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

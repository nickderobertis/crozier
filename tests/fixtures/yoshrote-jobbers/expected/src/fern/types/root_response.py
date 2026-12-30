

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RootResponse(UniversalBaseModel):
    """
    Response model for the root endpoint.
    """

    message: str = pydantic.Field()
    """
    Welcome message.
    """

    tasks: typing.List[typing.List[typing.Any]] = pydantic.Field()
    """
    List of registered tasks with their versions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

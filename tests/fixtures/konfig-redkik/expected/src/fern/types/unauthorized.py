

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .generic_error import GenericError


class Unauthorized(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    The error name
    """

    message: str = pydantic.Field()
    """
    An error message
    """

    status: float = pydantic.Field()
    """
    The status code of the exception
    """

    errors: typing.Optional[typing.List[GenericError]] = pydantic.Field(default=None)
    """
    A list of related errors
    """

    stack: typing.Optional[str] = pydantic.Field(default=None)
    """
    The stack trace (only in development mode)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .error_errno import ErrorErrno


class Error(UniversalBaseModel):
    """
    The error body for any non-success response.
    """

    errno: ErrorErrno = pydantic.Field()
    """
    The symbolic errno.
    """

    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

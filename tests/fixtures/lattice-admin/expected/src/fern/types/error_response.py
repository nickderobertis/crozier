

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .error_response_code import ErrorResponseCode
from .error_response_details import ErrorResponseDetails


class ErrorResponse(UniversalBaseModel):
    error: str = pydantic.Field()
    """
    Human-readable error message
    """

    code: ErrorResponseCode = pydantic.Field()
    """
    Machine-readable error code
    """

    details: typing.Optional[ErrorResponseDetails] = pydantic.Field(default=None)
    """
    Additional error details
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .api_error_response_data import ApiErrorResponseData


class ApiErrorResponse(UniversalBaseModel):
    """
    Standard error response format.
    """

    status: typing.Optional[int] = pydantic.Field(default=None)
    """
    HTTP status code.
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable error message.
    """

    data: typing.Optional[ApiErrorResponseData] = pydantic.Field(default=None)
    """
    Additional error details. For validation errors, this is an array of human-readable messages.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

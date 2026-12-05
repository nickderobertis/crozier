

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RealtimeServerEventErrorError(UniversalBaseModel):
    """
    Details of the error.
    """

    type: str = pydantic.Field()
    """
    The type of error (e.g., "invalid_request_error", "server_error").
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error code, if any.
    """

    message: str = pydantic.Field()
    """
    A human-readable error message.
    """

    param: typing.Optional[str] = pydantic.Field(default=None)
    """
    Parameter related to the error, if any.
    """

    event_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The event_id of the client event that caused the error, if applicable.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

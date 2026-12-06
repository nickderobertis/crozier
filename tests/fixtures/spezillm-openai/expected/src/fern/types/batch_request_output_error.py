

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BatchRequestOutputError(UniversalBaseModel):
    """
    For requests that failed with a non-HTTP error, this will contain more information on the cause of the failure.
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    A machine-readable error code.
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human-readable error message.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

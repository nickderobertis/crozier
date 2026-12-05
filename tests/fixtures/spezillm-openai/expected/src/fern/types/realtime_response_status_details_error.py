

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RealtimeResponseStatusDetailsError(UniversalBaseModel):
    """
    A description of the error that caused the response to fail,
    populated when the `status` is `failed`.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of error.
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error code, if any.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

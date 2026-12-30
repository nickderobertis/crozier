

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CheckinResponse(UniversalBaseModel):
    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    message if reached limit, else empty string.
    """

    status: typing.Optional[int] = pydantic.Field(default=None)
    """
    1 if limit reached, else 0
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

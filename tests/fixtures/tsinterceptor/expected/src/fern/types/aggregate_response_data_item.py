

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AggregateResponseDataItem(UniversalBaseModel):
    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The value of the dimension
    """

    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    The count of messages for this value
    """

    success: typing.Optional[int] = pydantic.Field(default=None)
    """
    The count of successful messages
    """

    error: typing.Optional[int] = pydantic.Field(default=None)
    """
    The count of error messages
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

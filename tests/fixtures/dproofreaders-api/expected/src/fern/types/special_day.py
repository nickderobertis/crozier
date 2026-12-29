

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SpecialDay(UniversalBaseModel):
    id: str
    name: typing.Optional[str] = None
    comment: typing.Optional[str] = None
    url: typing.Optional[str] = None
    color: typing.Optional[str] = None
    symbol: typing.Optional[str] = None
    date_open_month: typing.Optional[int] = pydantic.Field(default=None)
    """
    Month the special day opens
    """

    date_open_day: typing.Optional[int] = pydantic.Field(default=None)
    """
    Day of the month the special day opens
    """

    date_close_month: typing.Optional[int] = pydantic.Field(default=None)
    """
    Month the special day closes
    """

    date_close_day: typing.Optional[int] = pydantic.Field(default=None)
    """
    Day of the month the special day closes
    """

    enabled: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

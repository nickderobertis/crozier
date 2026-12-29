

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LocalDate(UniversalBaseModel):
    """
    Represents a date object (without time part)
    """

    day: typing.Optional[int] = pydantic.Field(default=None)
    """
    A day of the month. Available values: 1-31
    """

    month: typing.Optional[int] = pydantic.Field(default=None)
    """
    A month of the year. Available values: 1-12
    """

    year: typing.Optional[int] = pydantic.Field(default=None)
    """
    A year. Example: 2020
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

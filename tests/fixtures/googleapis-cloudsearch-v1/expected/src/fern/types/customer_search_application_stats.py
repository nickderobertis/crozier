

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .date import Date


class CustomerSearchApplicationStats(UniversalBaseModel):
    """
    Search application stats for a customer for the given date.
    """

    count: typing.Optional[str] = pydantic.Field(default=None)
    """
    The count of search applications for the date.
    """

    date: typing.Optional[Date] = pydantic.Field(default=None)
    """
    The date for which search application stats were calculated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .country_code import CountryCode
from .date_no_time import DateNoTime


class BusinessBusinessIncorporation(UniversalBaseModel):
    """
    Business incorporation information.
    """

    incorporation_country_code: typing.Optional[CountryCode] = pydantic.Field(default=None)
    """
    The incorporation country code.
    """

    incorporation_date: typing.Optional[DateNoTime] = pydantic.Field(default=None)
    """
    date of incorporation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

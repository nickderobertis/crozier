

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AppsPeopleOzExternalMergedpeopleapiOpeningHoursEndpoint(UniversalBaseModel):
    day: typing.Optional[int] = pydantic.Field(default=None)
    """
    A day of the week, as an integer in the range 0-6. 0 is Sunday, 1 is Monday, etc.
    """

    time: typing.Optional[str] = pydantic.Field(default=None)
    """
    A time in 24-hour "hhmm" format (i.e. range is 0000 to 2359).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleTypeTimeZone(UniversalBaseModel):
    """
    Represents a time zone from the [IANA Time Zone Database](https://www.iana.org/time-zones).
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    IANA Time Zone Database time zone, e.g. "America/New_York".
    """

    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. IANA Time Zone Database version number, e.g. "2019a".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

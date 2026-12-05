

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WebSearchLocation(UniversalBaseModel):
    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    The two-letter 
    [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1) of the user,
    e.g. `US`.
    """

    region: typing.Optional[str] = pydantic.Field(default=None)
    """
    Free text input for the region of the user, e.g. `California`.
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    Free text input for the city of the user, e.g. `San Francisco`.
    """

    timezone: typing.Optional[str] = pydantic.Field(default=None)
    """
    The [IANA timezone](https://timeapi.io/documentation/iana-timezones) 
    of the user, e.g. `America/Los_Angeles`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

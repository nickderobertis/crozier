

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LowArray(UniversalBaseModel):
    subarray: str = pydantic.Field()
    """
    Low Sub Array
    """

    number_of_stations: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of stations to use in the observation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

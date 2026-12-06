

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TankSnapshot(UniversalBaseModel):
    resource: str
    amount: float
    capacity: float
    fraction: typing.Optional[float] = pydantic.Field(default=None)
    """
    Fill fraction 0..1.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

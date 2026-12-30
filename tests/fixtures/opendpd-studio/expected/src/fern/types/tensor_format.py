

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TensorFormat(UniversalBaseModel):
    """
    How one weight tensor was quantised: its fraction and the range it had to hold.
    """

    bits: int
    frac: int
    max_abs_float: float
    name: str
    saturated: int
    shape: typing.List[int]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SpotObject(UniversalBaseModel):
    """
    One scene object: a shape/color/size bundle at a grid cell.

    ``column`` / ``row`` are the internal geometry (never shown to agents);
    ``region`` is the coarse 3x3 area the agents actually see.
    """

    shape: str
    color: str
    size: str
    column: int
    row: int
    region: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

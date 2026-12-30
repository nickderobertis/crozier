

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class Coordinate(UniversalBaseModel):
    x: typing.Optional[float] = None
    y: typing.Optional[float] = None
    z: typing.Optional[float] = None
    coordinate: typing.Optional["Coordinate"] = None
    m: typing.Optional[float] = None
    valid: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Coordinate)

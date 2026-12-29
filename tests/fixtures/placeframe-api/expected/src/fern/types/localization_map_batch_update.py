

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LocalizationMapBatchUpdate(UniversalBaseModel):
    reconstruction_id: typing.Optional[str] = None
    id: str
    rotation_y: typing.Optional[float] = None
    position_x: typing.Optional[float] = None
    position_y: typing.Optional[float] = None
    position_z: typing.Optional[float] = None
    rotation_x: typing.Optional[float] = None
    rotation_z: typing.Optional[float] = None
    rotation_w: typing.Optional[float] = None
    color: typing.Optional[int] = None
    active: typing.Optional[bool] = None
    lighting: typing.Optional[int] = None
    name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

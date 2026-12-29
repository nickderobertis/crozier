

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LocalizationMapRead(UniversalBaseModel):
    reconstruction_id: str
    id: str
    rotation_y: float
    position_x: float
    position_y: float
    position_z: float
    rotation_x: float
    updated_at: dt.datetime = pydantic.Field()
    """
    datetime with the constraint that the value must have timezone info
    """

    rotation_z: float
    rotation_w: float
    color: int
    created_at: dt.datetime = pydantic.Field()
    """
    datetime with the constraint that the value must have timezone info
    """

    active: bool
    lighting: typing.Optional[int] = None
    name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

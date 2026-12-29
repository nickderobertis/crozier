

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .label_type import LabelType
from .link_type import LinkType


class NodeRead(UniversalBaseModel):
    id: str
    rotation_z: float
    position_y: float
    position_z: float
    rotation_x: float
    rotation_y: float
    created_at: dt.datetime = pydantic.Field()
    """
    datetime with the constraint that the value must have timezone info
    """

    rotation_w: float
    updated_at: dt.datetime = pydantic.Field()
    """
    datetime with the constraint that the value must have timezone info
    """

    position_x: float
    link_type: LinkType
    label_type: LabelType
    active: bool
    layer_id: typing.Optional[str] = None
    parent_id: typing.Optional[str] = None
    label_width: typing.Optional[float] = None
    label_height: typing.Optional[float] = None
    label_scale: typing.Optional[float] = None
    link: typing.Optional[str] = None
    label: typing.Optional[str] = None
    name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

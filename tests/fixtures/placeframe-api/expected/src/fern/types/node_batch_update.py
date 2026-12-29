

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .label_type import LabelType
from .link_type import LinkType


class NodeBatchUpdate(UniversalBaseModel):
    id: str
    rotation_z: typing.Optional[float] = None
    position_y: typing.Optional[float] = None
    position_z: typing.Optional[float] = None
    rotation_x: typing.Optional[float] = None
    rotation_y: typing.Optional[float] = None
    rotation_w: typing.Optional[float] = None
    position_x: typing.Optional[float] = None
    link_type: typing.Optional[LinkType] = None
    label_type: typing.Optional[LabelType] = None
    active: typing.Optional[bool] = None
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

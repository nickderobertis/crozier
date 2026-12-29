

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .mission_add_map_layer import MissionAddMapLayer
from .mission_add_resource import MissionAddResource
from .mission_add_string import MissionAddString
from .mission_layer_type import MissionLayerType


class MissionLayer(UniversalBaseModel):
    name: typing.Optional[str] = None
    type: typing.Optional[MissionLayerType] = None
    parent_uid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="parentUid"), pydantic.Field(alias="parentUid")
    ] = None
    uid: typing.Optional[str] = None
    mission_layers: typing.Optional[typing.List["MissionLayer"]] = None
    uids: typing.Optional[typing.List[MissionAddString]] = None
    contents: typing.Optional[typing.List[MissionAddResource]] = None
    maplayers: typing.Optional[typing.List[MissionAddMapLayer]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(MissionLayer)

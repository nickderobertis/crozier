

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .related_node_info_node_type import RelatedNodeInfoNodeType


class RelatedNodeInfo(UniversalBaseModel):
    node_id: str
    node_type: typing.Optional[RelatedNodeInfoNodeType] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    hash: typing.Optional[str] = None
    class_name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

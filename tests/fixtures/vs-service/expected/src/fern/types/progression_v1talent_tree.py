

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .progression_v1talent_edge import ProgressionV1TalentEdge
from .progression_v1talent_node import ProgressionV1TalentNode


class ProgressionV1TalentTree(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    nodes: typing.Optional[typing.List[ProgressionV1TalentNode]] = None
    edges: typing.Optional[typing.List[ProgressionV1TalentEdge]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

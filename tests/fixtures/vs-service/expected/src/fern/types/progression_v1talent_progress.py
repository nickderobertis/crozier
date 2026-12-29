

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .progression_v1purchased_node import ProgressionV1PurchasedNode


class ProgressionV1TalentProgress(UniversalBaseModel):
    id: typing.Optional[str] = None
    tree_id: typing.Optional[str] = None
    purchased_nodes: typing.Optional[typing.List[ProgressionV1PurchasedNode]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

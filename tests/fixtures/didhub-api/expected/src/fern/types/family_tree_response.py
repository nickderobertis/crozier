

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class FamilyTreeResponse(UniversalBaseModel):
    root: "FamilyTreeNode"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .family_tree_node import FamilyTreeNode

update_forward_refs(FamilyTreeResponse, FamilyTreeNode=FamilyTreeNode)

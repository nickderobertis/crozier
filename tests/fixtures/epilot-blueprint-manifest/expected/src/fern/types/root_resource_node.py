

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, update_forward_refs
from .common_resource_node import CommonResourceNode
from .plan_changes import PlanChanges
from .virtual_resource_node_group import VirtualResourceNodeGroup


class RootResourceNode(CommonResourceNode):
    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    Terraform address of the resource
    """

    dependencies: typing.Optional[typing.List[VirtualResourceNodeGroup]] = pydantic.Field(default=None)
    """
    Dependencies of the resource
    """

    changes: typing.Optional[PlanChanges] = None
    changes_reason: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Fields causing the updates / internal updates on a resource install
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(RootResourceNode)

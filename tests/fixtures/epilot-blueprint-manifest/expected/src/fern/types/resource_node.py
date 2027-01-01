

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .plan_changes import PlanChanges
from .resource_node_parents_item import ResourceNodeParentsItem
from .resource_node_type import ResourceNodeType


class ResourceNode(UniversalBaseModel):
    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    Terraform address of the resource
    """

    dependencies: typing.Optional[typing.List["ResourceNode"]] = pydantic.Field(default=None)
    """
    Dependencies of the resource
    """

    parents: typing.Optional[typing.List[ResourceNodeParentsItem]] = None
    source_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Original ID of the exported resource
    """

    changes: typing.Optional[PlanChanges] = None
    changes_reason: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Fields causing the updates / internal updates on a resource install
    """

    id: str = pydantic.Field()
    """
    ID of the resource
    """

    type: ResourceNodeType
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the resource
    """

    is_virtual: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the resource is virtual
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(ResourceNode)

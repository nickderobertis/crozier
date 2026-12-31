

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .blueprint_resource_id import BlueprintResourceId
from .blueprint_resource_impact_on_install_item import BlueprintResourceImpactOnInstallItem
from .resource_node_type import ResourceNodeType


class BlueprintResource(UniversalBaseModel):
    id: BlueprintResourceId
    name: typing.Optional[str] = None
    type: ResourceNodeType
    address: typing.Optional[str] = None
    is_root: typing.Optional[bool] = pydantic.Field(default=None)
    """
    When a resource is marked as root, we'll be able to keep track of it's dependencies
    """

    is_ready: typing.Optional[bool] = pydantic.Field(default=None)
    """
    when editing a blueprint, this indicates if the resource is ready to be exported and when installing a blueprint, this indicates if the resource is ready to be used
    """

    is_hidden: typing.Optional[bool] = pydantic.Field(default=None)
    """
    When a resource is marked as hidden, it's used to hide it from the UI
    """

    is_disabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    When a resource is marked as disabled, it will be skipped during export
    """

    hard_dependencies: typing.Optional[typing.List[ResourceNodeType]] = None
    parent_resource_ids: typing.Optional[typing.List[BlueprintResourceId]] = pydantic.Field(default=None)
    """
    Used to automatically remove resources with hard dependencies and to block deletion of resources with hard dependencies
    """

    depends_on_addresses: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Terraform addresses this resource references (for dependency-aware ignore)
    """

    impact_on_install: typing.Optional[typing.List[BlueprintResourceImpactOnInstallItem]] = None
    impact_on_install_reason: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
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

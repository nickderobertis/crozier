

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .resource_node_type import ResourceNodeType


class SelectedResourcesExportedRootResourcesItem(UniversalBaseModel):
    id: str
    type: ResourceNodeType
    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    Terraform address of the resource
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .resource_node_type import ResourceNodeType


class CommonResourceNode(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    ID of the resource
    """

    type: ResourceNodeType
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the resource
    """

    source_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Source ID of the resource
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



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .json_node import JsonNode
from .resource_list_type import ResourceListType


class ResourceListModel(UniversalBaseModel):
    """
    Model for Resource List
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Resource list id
    """

    name: str = pydantic.Field()
    """
    Name
    """

    resource_list_type: typing_extensions.Annotated[
        ResourceListType, FieldMetadata(alias="resourceListType"), pydantic.Field(alias="resourceListType")
    ]
    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description
    """

    last_modified_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastModifiedBy"),
        pydantic.Field(alias="lastModifiedBy", description="Last modified by"),
    ] = None
    """
    Last modified by
    """

    last_modified_ts: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastModifiedTs"),
        pydantic.Field(alias="lastModifiedTs", description="Last modified time"),
    ] = None
    """
    Last modified time
    """

    members: JsonNode

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

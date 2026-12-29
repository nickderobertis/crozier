

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .resource_list_type import ResourceListType


class ResourceListNames(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Resource List id
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name
    """

    resource_list_type: typing_extensions.Annotated[
        ResourceListType, FieldMetadata(alias="resourceListType"), pydantic.Field(alias="resourceListType")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

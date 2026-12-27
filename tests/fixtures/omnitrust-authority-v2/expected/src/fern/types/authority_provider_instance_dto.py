

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class AuthorityProviderInstanceDto(UniversalBaseModel):
    uuid_: typing_extensions.Annotated[
        str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid", description="Object identifier")
    ]
    """
    Object identifier
    """

    name: str = pydantic.Field()
    """
    Object Name
    """

    attributes: typing.List["BaseAttributeDto"] = pydantic.Field()
    """
    List of Authority instance Attributes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .base_attribute_dto import BaseAttributeDto
from .base_attribute_dto_v3 import BaseAttributeDtoV3
from .group_attribute_v3 import GroupAttributeV3

update_forward_refs(
    AuthorityProviderInstanceDto,
    BaseAttributeDto=BaseAttributeDto,
    BaseAttributeDtoV3=BaseAttributeDtoV3,
    GroupAttributeV3=GroupAttributeV3,
)

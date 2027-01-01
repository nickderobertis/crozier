

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .role_attributes import RoleAttributes
from .role_relationships import RoleRelationships


class Role(UniversalBaseModel):
    """
    Role resource
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Resource unique identifier
    """

    type: str = pydantic.Field()
    """
    Resource type
    """

    attributes: RoleAttributes
    relationships: typing.Optional[RoleRelationships] = pydantic.Field(default=None)
    """
    Related resources to this *Role* resource
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

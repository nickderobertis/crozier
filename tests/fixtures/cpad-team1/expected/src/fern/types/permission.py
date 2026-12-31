

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .permission_attributes import PermissionAttributes


class Permission(UniversalBaseModel):
    """
    Permission resource
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Resource unique identifier
    """

    type: str = pydantic.Field()
    """
    Resource type
    """

    attributes: PermissionAttributes

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

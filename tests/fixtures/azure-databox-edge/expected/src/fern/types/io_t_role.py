

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .io_t_role_properties import IoTRoleProperties
from .role_kind import RoleKind


class IoTRole(UniversalBaseModel):
    """
    Compute role.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The path ID that uniquely identifies the object.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The object name.
    """

    properties: typing.Optional[IoTRoleProperties] = None
    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The hierarchical type of the object.
    """

    kind: RoleKind = pydantic.Field()
    """
    Role type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

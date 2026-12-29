

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .permissions import Permissions
from .role_dto import RoleDto


class AccessControlVm(UniversalBaseModel):
    roles: typing.Optional[typing.List[RoleDto]] = None
    available_permissions: typing_extensions.Annotated[
        typing.Optional[typing.List[Permissions]],
        FieldMetadata(alias="availablePermissions"),
        pydantic.Field(alias="availablePermissions"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

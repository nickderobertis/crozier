

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .database_token_permission_action import DatabaseTokenPermissionAction
from .database_token_permission_resource import DatabaseTokenPermissionResource


class DatabaseTokenPermission(UniversalBaseModel):
    """
    The description of the database token
    """

    action: typing.Optional[DatabaseTokenPermissionAction] = None
    resource: typing.Optional[DatabaseTokenPermissionResource] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

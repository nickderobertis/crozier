

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .list_user_permission_group_membership import ListUserPermissionGroupMembership


class PatchedListUserPermissionGroup(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    users: typing.Optional[typing.List[ListUserPermissionGroupMembership]] = None
    is_default: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If set to true, all new users will be added to this group
    """

    external_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique ID of the group in an external system
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

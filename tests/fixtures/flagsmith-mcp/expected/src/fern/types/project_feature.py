

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_feature_type import ProjectFeatureType
from .user_list import UserList
from .user_permission_group_summary import UserPermissionGroupSummary


class ProjectFeature(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: str
    created_date: typing.Optional[dt.datetime] = None
    description: typing.Optional[str] = None
    initial_value: typing.Optional[str] = None
    default_enabled: typing.Optional[bool] = None
    type: typing.Optional[ProjectFeatureType] = None
    owners: typing.Optional[typing.List[UserList]] = None
    group_owners: typing.Optional[typing.List[UserPermissionGroupSummary]] = None
    is_server_key_only: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

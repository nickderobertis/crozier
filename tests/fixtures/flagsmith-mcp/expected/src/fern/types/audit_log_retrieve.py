

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .audit_log_retrieve_change_details_item import AuditLogRetrieveChangeDetailsItem
from .change_type_enum import ChangeTypeEnum
from .environment_serializer_light import EnvironmentSerializerLight
from .project_list import ProjectList
from .user_list import UserList


class AuditLogRetrieve(UniversalBaseModel):
    id: typing.Optional[int] = None
    created_date: dt.datetime
    log: str
    author: UserList
    environment: EnvironmentSerializerLight
    project: ProjectList
    related_object_id: typing.Optional[int] = None
    related_object_uuid: typing.Optional[str] = None
    related_object_type: typing.Optional[str] = None
    is_system_event: typing.Optional[bool] = None
    change_details: typing.Optional[typing.List[AuditLogRetrieveChangeDetailsItem]] = None
    change_type: typing.Optional[ChangeTypeEnum] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

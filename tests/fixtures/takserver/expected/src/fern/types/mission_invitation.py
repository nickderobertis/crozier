

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .mission_role import MissionRole


class MissionInvitation(UniversalBaseModel):
    mission_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="missionName"), pydantic.Field(alias="missionName")
    ] = None
    invitee: typing.Optional[str] = None
    type: typing.Optional[str] = None
    creator_uid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="creatorUid"), pydantic.Field(alias="creatorUid")
    ] = None
    create_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createTime"), pydantic.Field(alias="createTime")
    ] = None
    token: typing.Optional[str] = None
    role: typing.Optional[MissionRole] = None
    mission_guid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="missionGuid"), pydantic.Field(alias="missionGuid")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

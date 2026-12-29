

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .external_mission_data import ExternalMissionData
from .log_entry import LogEntry
from .map_layer import MapLayer
from .mission_add_resource import MissionAddResource
from .mission_add_string import MissionAddString
from .mission_change import MissionChange
from .mission_feed import MissionFeed
from .mission_role import MissionRole


class Mission(UniversalBaseModel):
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    chat_room: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="chatRoom"), pydantic.Field(alias="chatRoom")
    ] = None
    base_layer: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="baseLayer"), pydantic.Field(alias="baseLayer")
    ] = None
    bbox: typing.Optional[str] = None
    bounding_polygon: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="boundingPolygon"), pydantic.Field(alias="boundingPolygon")
    ] = None
    path: typing.Optional[str] = None
    classification: typing.Optional[str] = None
    tool: typing.Optional[str] = None
    keywords: typing.Optional[typing.List[str]] = None
    creator_uid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="creatorUid"), pydantic.Field(alias="creatorUid")
    ] = None
    create_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createTime"), pydantic.Field(alias="createTime")
    ] = None
    last_edited: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastEdited"), pydantic.Field(alias="lastEdited")
    ] = None
    groups: typing.Optional[typing.List[str]] = None
    external_data: typing_extensions.Annotated[
        typing.Optional[typing.List[ExternalMissionData]],
        FieldMetadata(alias="externalData"),
        pydantic.Field(alias="externalData"),
    ] = None
    feeds: typing.Optional[typing.List[MissionFeed]] = None
    map_layers: typing_extensions.Annotated[
        typing.Optional[typing.List[MapLayer]], FieldMetadata(alias="mapLayers"), pydantic.Field(alias="mapLayers")
    ] = None
    default_role: typing_extensions.Annotated[
        typing.Optional[MissionRole], FieldMetadata(alias="defaultRole"), pydantic.Field(alias="defaultRole")
    ] = None
    owner_role: typing_extensions.Annotated[
        typing.Optional[MissionRole], FieldMetadata(alias="ownerRole"), pydantic.Field(alias="ownerRole")
    ] = None
    invite_only: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="inviteOnly"), pydantic.Field(alias="inviteOnly")
    ] = None
    mission_changes: typing_extensions.Annotated[
        typing.Optional[typing.List[MissionChange]],
        FieldMetadata(alias="missionChanges"),
        pydantic.Field(alias="missionChanges"),
    ] = None
    logs: typing.Optional[typing.List[LogEntry]] = None
    expiration: typing.Optional[int] = None
    guid: typing.Optional[str] = None
    uids: typing.Optional[typing.List[MissionAddString]] = None
    contents: typing.Optional[typing.List[MissionAddResource]] = None
    token: typing.Optional[str] = None
    password_protected: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="passwordProtected"), pydantic.Field(alias="passwordProtected")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Mission)

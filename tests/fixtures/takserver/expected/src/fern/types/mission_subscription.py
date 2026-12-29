

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .mission import Mission
from .mission_role import MissionRole


class MissionSubscription(UniversalBaseModel):
    token: typing.Optional[str] = None
    mission: typing.Optional[Mission] = None
    client_uid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clientUid"), pydantic.Field(alias="clientUid")
    ] = None
    username: typing.Optional[str] = None
    create_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createTime"), pydantic.Field(alias="createTime")
    ] = None
    role: typing.Optional[MissionRole] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(MissionSubscription)

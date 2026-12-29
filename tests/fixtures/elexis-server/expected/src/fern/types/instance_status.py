

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .local_date_time import LocalDateTime
from .state import State


class InstanceStatus(UniversalBaseModel):
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    active_user: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="activeUser"), pydantic.Field(alias="activeUser")
    ] = None
    identifier: typing.Optional[str] = None
    version: typing.Optional[str] = None
    state: typing.Optional[State] = None
    operating_system: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="operatingSystem"), pydantic.Field(alias="operatingSystem")
    ] = None
    first_seen: typing_extensions.Annotated[
        typing.Optional[LocalDateTime], FieldMetadata(alias="firstSeen"), pydantic.Field(alias="firstSeen")
    ] = None
    last_update: typing_extensions.Annotated[
        typing.Optional[LocalDateTime], FieldMetadata(alias="lastUpdate"), pydantic.Field(alias="lastUpdate")
    ] = None
    remote_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="remoteAddress"), pydantic.Field(alias="remoteAddress")
    ] = None
    system_time: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="systemTime"), pydantic.Field(alias="systemTime")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

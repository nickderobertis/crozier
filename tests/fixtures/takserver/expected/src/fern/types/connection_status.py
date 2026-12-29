

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .connection_info import ConnectionInfo
from .connection_status_connection_status_value import ConnectionStatusConnectionStatusValue
from .federate import Federate
from .group import Group
from .user import User


class ConnectionStatus(UniversalBaseModel):
    node_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="nodeId"), pydantic.Field(alias="nodeId")
    ] = None
    connection: typing.Optional[ConnectionInfo] = None
    federate: typing.Optional[Federate] = None
    last_error: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastError"), pydantic.Field(alias="lastError")
    ] = None
    connection_status_value: typing_extensions.Annotated[
        typing.Optional[ConnectionStatusConnectionStatusValue],
        FieldMetadata(alias="connectionStatusValue"),
        pydantic.Field(alias="connectionStatusValue"),
    ] = None
    user: typing.Optional[User] = None
    groups: typing.Optional[typing.List[Group]] = None
    federate_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="federateName"), pydantic.Field(alias="federateName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(ConnectionStatus)

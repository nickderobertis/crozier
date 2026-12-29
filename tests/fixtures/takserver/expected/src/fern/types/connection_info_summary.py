

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .connection_info_summary_connection_status_value import ConnectionInfoSummaryConnectionStatusValue
from .federate import Federate
from .group import Group
from .user import User


class ConnectionInfoSummary(UniversalBaseModel):
    federate_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="federateId"), pydantic.Field(alias="federateId")
    ] = None
    federate_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="federateName"), pydantic.Field(alias="federateName")
    ] = None
    remote_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="remoteAddress"), pydantic.Field(alias="remoteAddress")
    ] = None
    remote_port: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="remotePort"), pydantic.Field(alias="remotePort")
    ] = None
    client: typing.Optional[bool] = None
    read_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="readCount"), pydantic.Field(alias="readCount")
    ] = None
    processed_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="processedCount"), pydantic.Field(alias="processedCount")
    ] = None
    connection_status_value: typing_extensions.Annotated[
        typing.Optional[ConnectionInfoSummaryConnectionStatusValue],
        FieldMetadata(alias="connectionStatusValue"),
        pydantic.Field(alias="connectionStatusValue"),
    ] = None
    last_error: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastError"), pydantic.Field(alias="lastError")
    ] = None
    federate_config: typing_extensions.Annotated[
        typing.Optional[Federate], FieldMetadata(alias="federateConfig"), pydantic.Field(alias="federateConfig")
    ] = None
    user: typing.Optional[User] = None
    groups: typing.Optional[typing.List[Group]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(ConnectionInfoSummary)



from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .connection_info_summary import ConnectionInfoSummary


class OutgoingConnectionSummary(UniversalBaseModel):
    connection_info_summary: typing_extensions.Annotated[
        typing.Optional[ConnectionInfoSummary],
        FieldMetadata(alias="connectionInfoSummary"),
        pydantic.Field(alias="connectionInfoSummary"),
    ] = None
    address: typing.Optional[str] = None
    port: typing.Optional[int] = None
    display_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="displayName"), pydantic.Field(alias="displayName")
    ] = None
    enabled: typing.Optional[bool] = None
    protocol_version: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="protocolVersion"), pydantic.Field(alias="protocolVersion")
    ] = None
    reconnect_interval: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="reconnectInterval"), pydantic.Field(alias="reconnectInterval")
    ] = None
    fallback: typing.Optional[str] = None
    max_retries: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxRetries"), pydantic.Field(alias="maxRetries")
    ] = None
    unlimited_retries: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="unlimitedRetries"), pydantic.Field(alias="unlimitedRetries")
    ] = None
    connection_token: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="connectionToken"), pydantic.Field(alias="connectionToken")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(OutgoingConnectionSummary)

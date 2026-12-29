

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .data_feed_auth import DataFeedAuth
from .filter import Filter


class DataFeed(UniversalBaseModel):
    filtergroup: typing.Optional[typing.List[str]] = None
    filter: typing.Optional[Filter] = None
    auth: typing.Optional[DataFeedAuth] = None
    auth_required: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="authRequired"), pydantic.Field(alias="authRequired")
    ] = None
    name: typing.Optional[str] = None
    protocol: typing.Optional[str] = None
    port: typing.Optional[int] = None
    group: typing.Optional[str] = None
    iface: typing.Optional[str] = None
    archive: typing.Optional[bool] = None
    anongroup: typing.Optional[bool] = None
    archive_only: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="archiveOnly"), pydantic.Field(alias="archiveOnly")
    ] = None
    core_version: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="coreVersion"), pydantic.Field(alias="coreVersion")
    ] = None
    sync_cache_retention_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="syncCacheRetentionSeconds"),
        pydantic.Field(alias="syncCacheRetentionSeconds"),
    ] = None
    max_message_read_size_bytes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxMessageReadSizeBytes"),
        pydantic.Field(alias="maxMessageReadSizeBytes"),
    ] = None
    core_version2tls_versions: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="coreVersion2TlsVersions"),
        pydantic.Field(alias="coreVersion2TlsVersions"),
    ] = None
    federated: typing.Optional[bool] = None
    binary_payload_websocket_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="binaryPayloadWebsocketOnly"),
        pydantic.Field(alias="binaryPayloadWebsocketOnly"),
    ] = None
    quic_connection_timeout_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="quicConnectionTimeoutSeconds"),
        pydantic.Field(alias="quicConnectionTimeoutSeconds"),
    ] = None
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    type: str
    tag: typing.Optional[typing.List[str]] = None
    sync: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

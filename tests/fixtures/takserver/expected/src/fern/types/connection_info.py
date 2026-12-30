

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .connection_info_ca_cert import ConnectionInfoCaCert
from .connection_info_cert import ConnectionInfoCert
from .connection_info_processed_count import ConnectionInfoProcessedCount
from .connection_info_read_count import ConnectionInfoReadCount
from .input import Input


class ConnectionInfo(UniversalBaseModel):
    connection_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="connectionId"), pydantic.Field(alias="connectionId")
    ] = None
    node_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="nodeId"), pydantic.Field(alias="nodeId")
    ] = None
    port: typing.Optional[int] = None
    address: typing.Optional[str] = None
    tls: typing.Optional[bool] = None
    input: typing.Optional[Input] = None
    cert: typing.Optional[ConnectionInfoCert] = None
    ca_cert: typing_extensions.Annotated[
        typing.Optional[ConnectionInfoCaCert], FieldMetadata(alias="caCert"), pydantic.Field(alias="caCert")
    ] = None
    client: typing.Optional[bool] = None
    read_count: typing_extensions.Annotated[
        typing.Optional[ConnectionInfoReadCount], FieldMetadata(alias="readCount"), pydantic.Field(alias="readCount")
    ] = None
    processed_count: typing_extensions.Annotated[
        typing.Optional[ConnectionInfoProcessedCount],
        FieldMetadata(alias="processedCount"),
        pydantic.Field(alias="processedCount"),
    ] = None
    handler: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

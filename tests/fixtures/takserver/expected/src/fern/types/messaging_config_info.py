

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MessagingConfigInfo(UniversalBaseModel):
    latest_sa: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="latestSA"), pydantic.Field(alias="latestSA")
    ] = None
    num_db_connections: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numDbConnections"), pydantic.Field(alias="numDbConnections")
    ] = None
    num_auto_db_connections: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numAutoDbConnections"), pydantic.Field(alias="numAutoDbConnections")
    ] = None
    connection_pool_auto_size: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="connectionPoolAutoSize"),
        pydantic.Field(alias="connectionPoolAutoSize"),
    ] = None
    archive: typing.Optional[bool] = None
    db_username: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dbUsername"), pydantic.Field(alias="dbUsername")
    ] = None
    db_password: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dbPassword"), pydantic.Field(alias="dbPassword")
    ] = None
    db_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dbUrl"), pydantic.Field(alias="dbUrl")
    ] = None
    ssl_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="sslEnabled"), pydantic.Field(alias="sslEnabled")
    ] = None
    ssl_mode: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sslMode"), pydantic.Field(alias="sslMode")
    ] = None
    ssl_cert: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sslCert"), pydantic.Field(alias="sslCert")
    ] = None
    ssl_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sslKey"), pydantic.Field(alias="sslKey")
    ] = None
    ssl_root_cert: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sslRootCert"), pydantic.Field(alias="sslRootCert")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

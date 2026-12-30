

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .client_compliance_data_type import ClientComplianceDataType


class ClientComplianceData(UniversalBaseModel):
    client_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="clientId"),
        pydantic.Field(alias="clientId", description="Unique identifier for the client"),
    ] = None
    """
    Unique identifier for the client
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Display name of the client
    """

    type: typing.Optional[ClientComplianceDataType] = pydantic.Field(default=None)
    """
    Type of the client
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the client is enabled
    """

    auto_update: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="autoUpdate"),
        pydantic.Field(alias="autoUpdate", description="Whether the client has auto-update enabled"),
    ] = None
    """
    Whether the client has auto-update enabled
    """

    is_linked: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLinked"),
        pydantic.Field(
            alias="isLinked", description="Whether the client has a configuration path set (linked/managed client)"
        ),
    ] = None
    """
    Whether the client has a configuration path set (linked/managed client)
    """

    last_scanned_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastScannedAt"),
        pydantic.Field(alias="lastScannedAt", description="When the client was last scanned"),
    ] = None
    """
    When the client was last scanned
    """

    has_pending_operations: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasPendingOperations"),
        pydantic.Field(alias="hasPendingOperations", description="Whether the client has pending sync operations"),
    ] = None
    """
    Whether the client has pending sync operations
    """

    has_unmanaged_servers: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasUnmanagedServers"),
        pydantic.Field(alias="hasUnmanagedServers", description="Whether the client has access to unmanaged servers"),
    ] = None
    """
    Whether the client has access to unmanaged servers
    """

    has_non_secure_servers: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasNonSecureServers"),
        pydantic.Field(alias="hasNonSecureServers", description="Whether the client has access to non-secure servers"),
    ] = None
    """
    Whether the client has access to non-secure servers
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

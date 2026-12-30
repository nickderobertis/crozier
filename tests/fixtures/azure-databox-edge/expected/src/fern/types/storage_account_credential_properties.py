

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asymmetric_encrypted_secret import AsymmetricEncryptedSecret
from .storage_account_credential_properties_account_type import StorageAccountCredentialPropertiesAccountType
from .storage_account_credential_properties_ssl_status import StorageAccountCredentialPropertiesSslStatus


class StorageAccountCredentialProperties(UniversalBaseModel):
    """
    The storage account credential properties.
    """

    account_key: typing_extensions.Annotated[
        typing.Optional[AsymmetricEncryptedSecret],
        FieldMetadata(alias="accountKey"),
        pydantic.Field(alias="accountKey"),
    ] = None
    account_type: typing_extensions.Annotated[
        StorageAccountCredentialPropertiesAccountType,
        FieldMetadata(alias="accountType"),
        pydantic.Field(alias="accountType", description="Type of storage accessed on the storage account."),
    ]
    """
    Type of storage accessed on the storage account.
    """

    alias: str = pydantic.Field()
    """
    Alias for the storage account.
    """

    blob_domain_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="blobDomainName"),
        pydantic.Field(alias="blobDomainName", description="Blob end point for private clouds."),
    ] = None
    """
    Blob end point for private clouds.
    """

    connection_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="connectionString"),
        pydantic.Field(
            alias="connectionString",
            description="Connection string for the storage account. Use this string if username and account key are not specified.",
        ),
    ] = None
    """
    Connection string for the storage account. Use this string if username and account key are not specified.
    """

    ssl_status: typing_extensions.Annotated[
        StorageAccountCredentialPropertiesSslStatus,
        FieldMetadata(alias="sslStatus"),
        pydantic.Field(alias="sslStatus", description="Signifies whether SSL needs to be enabled or not."),
    ]
    """
    Signifies whether SSL needs to be enabled or not.
    """

    user_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="userName"),
        pydantic.Field(alias="userName", description="Username for the storage account."),
    ] = None
    """
    Username for the storage account.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

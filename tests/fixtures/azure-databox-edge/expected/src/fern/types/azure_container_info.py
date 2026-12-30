

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .azure_container_info_data_format import AzureContainerInfoDataFormat


class AzureContainerInfo(UniversalBaseModel):
    """
    Azure container mapping of the endpoint.
    """

    container_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="containerName"),
        pydantic.Field(
            alias="containerName",
            description="Container name (Based on the data format specified, this represents the name of Azure Files/Page blob/Block blob).",
        ),
    ]
    """
    Container name (Based on the data format specified, this represents the name of Azure Files/Page blob/Block blob).
    """

    data_format: typing_extensions.Annotated[
        AzureContainerInfoDataFormat,
        FieldMetadata(alias="dataFormat"),
        pydantic.Field(alias="dataFormat", description="Storage format used for the file represented by the share."),
    ]
    """
    Storage format used for the file represented by the share.
    """

    storage_account_credential_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="storageAccountCredentialId"),
        pydantic.Field(
            alias="storageAccountCredentialId",
            description="ID of the storage account credential used to access storage.",
        ),
    ]
    """
    ID of the storage account credential used to access storage.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

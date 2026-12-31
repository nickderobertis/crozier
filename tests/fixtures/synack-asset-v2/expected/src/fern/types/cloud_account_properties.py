

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .base64data import Base64Data
from .cloud_credential_format import CloudCredentialFormat
from .cloud_platform import CloudPlatform


class CloudAccountProperties(UniversalBaseModel):
    """
    Keeps credentials for accessing the cloud provider. Mandatory for assets of 'cloudaccount' type.
    """

    credential_data: typing_extensions.Annotated[
        Base64Data, FieldMetadata(alias="credentialData"), pydantic.Field(alias="credentialData")
    ]
    cloud_platform: typing_extensions.Annotated[
        CloudPlatform, FieldMetadata(alias="cloudPlatform"), pydantic.Field(alias="cloudPlatform")
    ]
    cloud_credential_format: typing_extensions.Annotated[
        CloudCredentialFormat,
        FieldMetadata(alias="cloudCredentialFormat"),
        pydantic.Field(alias="cloudCredentialFormat"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

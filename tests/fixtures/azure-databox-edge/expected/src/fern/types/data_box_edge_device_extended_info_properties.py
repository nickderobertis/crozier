

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DataBoxEdgeDeviceExtendedInfoProperties(UniversalBaseModel):
    """
    The properties of the Data Box Edge/Gateway device extended info.
    """

    encryption_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="encryptionKey"),
        pydantic.Field(
            alias="encryptionKey",
            description="The public part of the encryption certificate. Client uses this to encrypt any secret.",
        ),
    ] = None
    """
    The public part of the encryption certificate. Client uses this to encrypt any secret.
    """

    encryption_key_thumbprint: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="encryptionKeyThumbprint"),
        pydantic.Field(alias="encryptionKeyThumbprint", description="The digital signature of encrypted certificate."),
    ] = None
    """
    The digital signature of encrypted certificate.
    """

    resource_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="resourceKey"),
        pydantic.Field(alias="resourceKey", description="The Resource ID of the Resource."),
    ] = None
    """
    The Resource ID of the Resource.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

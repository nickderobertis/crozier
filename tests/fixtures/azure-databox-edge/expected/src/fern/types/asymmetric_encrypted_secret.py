

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asymmetric_encrypted_secret_encryption_algorithm import AsymmetricEncryptedSecretEncryptionAlgorithm


class AsymmetricEncryptedSecret(UniversalBaseModel):
    """
    Represent the secrets intended for encryption with asymmetric key pair.
    """

    encryption_algorithm: typing_extensions.Annotated[
        AsymmetricEncryptedSecretEncryptionAlgorithm,
        FieldMetadata(alias="encryptionAlgorithm"),
        pydantic.Field(alias="encryptionAlgorithm", description='The algorithm used to encrypt "Value".'),
    ]
    """
    The algorithm used to encrypt "Value".
    """

    encryption_cert_thumbprint: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="encryptionCertThumbprint"),
        pydantic.Field(
            alias="encryptionCertThumbprint",
            description='Thumbprint certificate used to encrypt \\"Value\\". If the value is unencrypted, it will be null.',
        ),
    ] = None
    """
    Thumbprint certificate used to encrypt \\"Value\\". If the value is unencrypted, it will be null.
    """

    value: str = pydantic.Field()
    """
    The value of the secret.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

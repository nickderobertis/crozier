

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EimConfigurationRequest(UniversalBaseModel):
    eim_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="eimId"),
        pydantic.Field(alias="eimId", description="Defaults to the configured server eIM ID for addEim when omitted."),
    ] = None
    """
    Defaults to the configured server eIM ID for addEim when omitted.
    """

    eim_fqdn: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="eimFqdn"),
        pydantic.Field(
            alias="eimFqdn", description="FQDN of the eIM or intermediate server. Required for initial provisioning."
        ),
    ] = None
    """
    FQDN of the eIM or intermediate server. Required for initial provisioning.
    """

    eim_id_type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="eimIdType"), pydantic.Field(alias="eimIdType")
    ] = None
    counter_value: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="counterValue"), pydantic.Field(alias="counterValue")
    ] = None
    association_token: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="associationToken"), pydantic.Field(alias="associationToken")
    ] = None
    eim_public_key_data_base64: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="eimPublicKeyDataBase64"),
        pydantic.Field(
            alias="eimPublicKeyDataBase64",
            description="X.509 SubjectPublicKeyInfo DER. If omitted for this eIM, the configured signer public key is used.",
        ),
    ] = None
    """
    X.509 SubjectPublicKeyInfo DER. If omitted for this eIM, the configured signer public key is used.
    """

    eim_certificate_base64: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="eimCertificateBase64"),
        pydantic.Field(
            alias="eimCertificateBase64",
            description="X.509 certificate DER. Mutually exclusive with eimPublicKeyDataBase64.",
        ),
    ] = None
    """
    X.509 certificate DER. Mutually exclusive with eimPublicKeyDataBase64.
    """

    euicc_ci_pk_id_base64: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="euiccCiPKIdBase64"), pydantic.Field(alias="euiccCiPKIdBase64")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .connection_info_ca_cert_issuer_dn import ConnectionInfoCaCertIssuerDn
from .connection_info_ca_cert_issuer_x500principal import ConnectionInfoCaCertIssuerX500Principal
from .connection_info_ca_cert_public_key import ConnectionInfoCaCertPublicKey
from .connection_info_ca_cert_subject_dn import ConnectionInfoCaCertSubjectDn
from .connection_info_ca_cert_subject_x500principal import ConnectionInfoCaCertSubjectX500Principal


class ConnectionInfoCaCert(UniversalBaseModel):
    type: typing.Optional[str] = None
    key_usage: typing_extensions.Annotated[
        typing.Optional[typing.List[bool]], FieldMetadata(alias="keyUsage"), pydantic.Field(alias="keyUsage")
    ] = None
    sig_alg_params: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sigAlgParams"), pydantic.Field(alias="sigAlgParams")
    ] = None
    sig_alg_oid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sigAlgOID"), pydantic.Field(alias="sigAlgOID")
    ] = None
    issuer_unique_id: typing_extensions.Annotated[
        typing.Optional[typing.List[bool]],
        FieldMetadata(alias="issuerUniqueID"),
        pydantic.Field(alias="issuerUniqueID"),
    ] = None
    subject_unique_id: typing_extensions.Annotated[
        typing.Optional[typing.List[bool]],
        FieldMetadata(alias="subjectUniqueID"),
        pydantic.Field(alias="subjectUniqueID"),
    ] = None
    subject_alternative_names: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.List[typing.Dict[str, typing.Any]]]],
        FieldMetadata(alias="subjectAlternativeNames"),
        pydantic.Field(alias="subjectAlternativeNames"),
    ] = None
    issuer_alternative_names: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.List[typing.Dict[str, typing.Any]]]],
        FieldMetadata(alias="issuerAlternativeNames"),
        pydantic.Field(alias="issuerAlternativeNames"),
    ] = None
    signature: typing.Optional[str] = None
    basic_constraints: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="basicConstraints"), pydantic.Field(alias="basicConstraints")
    ] = None
    issuer_x500principal: typing_extensions.Annotated[
        typing.Optional[ConnectionInfoCaCertIssuerX500Principal],
        FieldMetadata(alias="issuerX500Principal"),
        pydantic.Field(alias="issuerX500Principal"),
    ] = None
    subject_x500principal: typing_extensions.Annotated[
        typing.Optional[ConnectionInfoCaCertSubjectX500Principal],
        FieldMetadata(alias="subjectX500Principal"),
        pydantic.Field(alias="subjectX500Principal"),
    ] = None
    version: typing.Optional[int] = None
    serial_number: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="serialNumber"), pydantic.Field(alias="serialNumber")
    ] = None
    not_after: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="notAfter"), pydantic.Field(alias="notAfter")
    ] = None
    not_before: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="notBefore"), pydantic.Field(alias="notBefore")
    ] = None
    extended_key_usage: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="extendedKeyUsage"),
        pydantic.Field(alias="extendedKeyUsage"),
    ] = None
    issuer_dn: typing_extensions.Annotated[
        typing.Optional[ConnectionInfoCaCertIssuerDn], FieldMetadata(alias="issuerDN"), pydantic.Field(alias="issuerDN")
    ] = None
    tbscertificate: typing.Optional[str] = None
    sig_alg_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sigAlgName"), pydantic.Field(alias="sigAlgName")
    ] = None
    subject_dn: typing_extensions.Annotated[
        typing.Optional[ConnectionInfoCaCertSubjectDn],
        FieldMetadata(alias="subjectDN"),
        pydantic.Field(alias="subjectDN"),
    ] = None
    critical_extension_oi_ds: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="criticalExtensionOIDs"),
        pydantic.Field(alias="criticalExtensionOIDs"),
    ] = None
    non_critical_extension_oi_ds: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="nonCriticalExtensionOIDs"),
        pydantic.Field(alias="nonCriticalExtensionOIDs"),
    ] = None
    encoded: typing.Optional[str] = None
    public_key: typing_extensions.Annotated[
        typing.Optional[ConnectionInfoCaCertPublicKey],
        FieldMetadata(alias="publicKey"),
        pydantic.Field(alias="publicKey"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

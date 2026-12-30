

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SecurityConfigInfo(UniversalBaseModel):
    keystore_file: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="keystoreFile"), pydantic.Field(alias="keystoreFile")
    ] = None
    truststore_file: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="truststoreFile"), pydantic.Field(alias="truststoreFile")
    ] = None
    keystore_pass: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="keystorePass"), pydantic.Field(alias="keystorePass")
    ] = None
    truststore_pass: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="truststorePass"), pydantic.Field(alias="truststorePass")
    ] = None
    tls_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tlsVersion"), pydantic.Field(alias="tlsVersion")
    ] = None
    x509groups: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="x509Groups"), pydantic.Field(alias="x509Groups")
    ] = None
    x509add_anon: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="x509addAnon"), pydantic.Field(alias="x509addAnon")
    ] = None
    enable_enrollment: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="enableEnrollment"), pydantic.Field(alias="enableEnrollment")
    ] = None
    ca_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="caType"), pydantic.Field(alias="caType")
    ] = None
    signing_keystore_file: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="signingKeystoreFile"), pydantic.Field(alias="signingKeystoreFile")
    ] = None
    signing_keystore_pass: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="signingKeystorePass"), pydantic.Field(alias="signingKeystorePass")
    ] = None
    validity_days: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="validityDays"), pydantic.Field(alias="validityDays")
    ] = None
    msca_user_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="mscaUserName"), pydantic.Field(alias="mscaUserName")
    ] = None
    msca_password: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="mscaPassword"), pydantic.Field(alias="mscaPassword")
    ] = None
    msca_truststore: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="mscaTruststore"), pydantic.Field(alias="mscaTruststore")
    ] = None
    msca_truststore_pass: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="mscaTruststorePass"), pydantic.Field(alias="mscaTruststorePass")
    ] = None
    msca_template_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="mscaTemplateName"), pydantic.Field(alias="mscaTemplateName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TakServerCaConfig(UniversalBaseModel):
    keystore: typing.Optional[str] = None
    keystore_file: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="keystoreFile"), pydantic.Field(alias="keystoreFile")
    ] = None
    keystore_pass: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="keystorePass"), pydantic.Field(alias="keystorePass")
    ] = None
    validity_days: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="validityDays"), pydantic.Field(alias="validityDays")
    ] = None
    validity_hours: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="validityHours"), pydantic.Field(alias="validityHours")
    ] = None
    validity_not_before_offset_minutes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="validityNotBeforeOffsetMinutes"),
        pydantic.Field(alias="validityNotBeforeOffsetMinutes"),
    ] = None
    signature_alg: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="signatureAlg"), pydantic.Field(alias="signatureAlg")
    ] = None
    use_token_expiration: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="useTokenExpiration"), pydantic.Field(alias="useTokenExpiration")
    ] = None
    cakey: typing.Optional[str] = None
    cacertificate: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

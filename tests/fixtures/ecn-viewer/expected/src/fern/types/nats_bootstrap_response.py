

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NatsBootstrapResponse(UniversalBaseModel):
    operator_jwt: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="operatorJwt"), pydantic.Field(alias="operatorJwt")
    ] = None
    operator_public_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="operatorPublicKey"), pydantic.Field(alias="operatorPublicKey")
    ] = None
    operator_seed: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="operatorSeed"), pydantic.Field(alias="operatorSeed")
    ] = None
    system_account_jwt: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="systemAccountJwt"), pydantic.Field(alias="systemAccountJwt")
    ] = None
    system_account_public_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="systemAccountPublicKey"),
        pydantic.Field(alias="systemAccountPublicKey"),
    ] = None
    sys_user_creds_base64: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sysUserCredsBase64"), pydantic.Field(alias="sysUserCredsBase64")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

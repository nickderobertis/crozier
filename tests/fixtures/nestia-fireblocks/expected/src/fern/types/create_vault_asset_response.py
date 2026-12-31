

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CreateVaultAssetResponse(UniversalBaseModel):
    id: typing.Optional[str] = None
    address: typing.Optional[str] = None
    legacy_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="legacyAddress"), pydantic.Field(alias="legacyAddress")
    ] = None
    enterprise_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="enterpriseAddress"), pydantic.Field(alias="enterpriseAddress")
    ] = None
    tag: typing.Optional[str] = None
    eos_account_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="eosAccountName"), pydantic.Field(alias="eosAccountName")
    ] = None
    status: typing.Optional[str] = None
    activation_tx_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="activationTxId"), pydantic.Field(alias="activationTxId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

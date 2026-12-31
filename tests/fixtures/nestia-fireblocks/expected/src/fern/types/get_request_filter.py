

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GetRequestFilter(UniversalBaseModel):
    id: typing.Optional[str] = None
    user_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userId"), pydantic.Field(alias="userId")
    ] = None
    vault_account_id: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="vaultAccountId"), pydantic.Field(alias="vaultAccountId")
    ] = None
    connection_method: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="connectionMethod"), pydantic.Field(alias="connectionMethod")
    ] = None
    fee_level: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="feeLevel"), pydantic.Field(alias="feeLevel")
    ] = None
    app_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="appUrl"), pydantic.Field(alias="appUrl")
    ] = None
    app_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="appName"), pydantic.Field(alias="appName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .vault_account import VaultAccount
from .vault_accounts_paged_response_paging import VaultAccountsPagedResponsePaging


class VaultAccountsPagedResponse(UniversalBaseModel):
    accounts: typing.Optional[typing.List[VaultAccount]] = None
    paging: typing.Optional[VaultAccountsPagedResponsePaging] = None
    previous_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="previousUrl"), pydantic.Field(alias="previousUrl")
    ] = None
    next_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="nextUrl"), pydantic.Field(alias="nextUrl")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

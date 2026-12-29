

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_external_account_sub_type_code import AeExternalAccountSubTypeCode
from .ae_statements_statements_item import AeStatementsStatementsItem


class AeStatements(UniversalBaseModel):
    account_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="AccountId"),
        pydantic.Field(
            alias="AccountId",
            description="\r\nA unique and immutable identifier produced by the LFI to identify the account resource.This identifier has no meaning to the account owner.",
        ),
    ]
    """
    
    A unique and immutable identifier produced by the LFI to identify the account resource.This identifier has no meaning to the account owner.
    """

    account_sub_type: typing_extensions.Annotated[
        AeExternalAccountSubTypeCode, FieldMetadata(alias="AccountSubType"), pydantic.Field(alias="AccountSubType")
    ]
    statements: typing_extensions.Annotated[
        typing.List[AeStatementsStatementsItem],
        FieldMetadata(alias="Statements"),
        pydantic.Field(
            alias="Statements",
            description="Array containing details of periodic statements. Each statement includes key financial metrics, balances, summaries, and payment details for a specific statement cycle",
        ),
    ]
    """
    Array containing details of periodic statements. Each statement includes key financial metrics, balances, summaries, and payment details for a specific statement cycle
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_statements_statements_item_expected_next_statement_item_amount import (
    AeStatementsStatementsItemExpectedNextStatementItemAmount,
)
from .ae_statements_statements_item_expected_next_statement_item_type import (
    AeStatementsStatementsItemExpectedNextStatementItemType,
)


class AeStatementsStatementsItemExpectedNextStatementItem(UniversalBaseModel):
    type: typing_extensions.Annotated[
        typing.Optional[AeStatementsStatementsItemExpectedNextStatementItemType],
        FieldMetadata(alias="Type"),
        pydantic.Field(alias="Type", description="Statement type."),
    ] = None
    """
    Statement type.
    """

    amount: typing_extensions.Annotated[
        typing.Optional[AeStatementsStatementsItemExpectedNextStatementItemAmount],
        FieldMetadata(alias="Amount"),
        pydantic.Field(alias="Amount", description="Statement amount, according to `Type` value."),
    ] = None
    """
    Statement amount, according to `Type` value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

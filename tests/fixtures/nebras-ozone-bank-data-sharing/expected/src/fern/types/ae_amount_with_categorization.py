

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_amount_with_categorization_amount import AeAmountWithCategorizationAmount
from .ae_balance_category import AeBalanceCategory


class AeAmountWithCategorization(UniversalBaseModel):
    balance_category: typing_extensions.Annotated[
        AeBalanceCategory, FieldMetadata(alias="BalanceCategory"), pydantic.Field(alias="BalanceCategory")
    ]
    amount: typing_extensions.Annotated[
        AeAmountWithCategorizationAmount,
        FieldMetadata(alias="Amount"),
        pydantic.Field(
            alias="Amount", description="The value of the categorized balance, incorporating `Amount` and `Currency`."
        ),
    ]
    """
    The value of the categorized balance, incorporating `Amount` and `Currency`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

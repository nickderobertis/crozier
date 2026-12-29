

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_amount_with_categorization import AeAmountWithCategorization
from .ae_balance_with_categorization_amount import AeBalanceWithCategorizationAmount


class AeBalanceWithCategorization(UniversalBaseModel):
    amount: typing_extensions.Annotated[
        AeBalanceWithCategorizationAmount,
        FieldMetadata(alias="Amount"),
        pydantic.Field(
            alias="Amount", description="The value of the balance on account, incorporating `Amount` and `Currency`."
        ),
    ]
    """
    The value of the balance on account, incorporating `Amount` and `Currency`.
    """

    components: typing_extensions.Annotated[
        typing.Optional[typing.List[AeAmountWithCategorization]],
        FieldMetadata(alias="Components"),
        pydantic.Field(
            alias="Components",
            description="Components of the stated balance, defined by the value of `BalanceCategory`, that reflects a portion of the stated balance.",
        ),
    ] = None
    """
    Components of the stated balance, defined by the value of `BalanceCategory`, that reflects a portion of the stated balance.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

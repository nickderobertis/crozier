

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .income_income_type import IncomeIncomeType
from .income_recipient import IncomeRecipient


class Income(UniversalBaseModel):
    """
    An income reported by the applicant or co-applicant.
    """

    income_type: typing_extensions.Annotated[
        typing.Optional[IncomeIncomeType],
        FieldMetadata(alias="incomeType"),
        pydantic.Field(alias="incomeType", description="The type of income"),
    ] = None
    """
    The type of income
    """

    amount: typing.Optional[float] = pydantic.Field(default=None)
    """
    The income amount
    """

    income_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="incomeDate"),
        pydantic.Field(alias="incomeDate", description="The date the income was received"),
    ] = None
    """
    The date the income was received
    """

    recipient: typing.Optional[IncomeRecipient] = pydantic.Field(default=None)
    """
    Who received the income
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

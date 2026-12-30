

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .expense_category_pre_approve import ExpenseCategoryPreApprove


class ExpenseCategory(UniversalBaseModel):
    """
    Expense category for classifying expenses
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Category ID (use this when submitting an expense)
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Category name
    """

    pre_approve: typing.Optional[ExpenseCategoryPreApprove] = pydantic.Field(default=None)
    """
    Whether expenses in this category are pre-approved
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

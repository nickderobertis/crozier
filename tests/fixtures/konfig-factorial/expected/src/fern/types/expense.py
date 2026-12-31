

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .expense_status import ExpenseStatus


class Expense(UniversalBaseModel):
    id: typing.Optional[int] = None
    employee_id: typing.Optional[int] = None
    company_id: typing.Optional[int] = None
    merchant_name: typing.Optional[str] = None
    category: typing.Optional[str] = None
    creation_type: typing.Optional[str] = None
    reference: typing.Optional[str] = None
    amount: typing.Optional[int] = None
    vat_amount: typing.Optional[int] = None
    currency: typing.Optional[str] = None
    status: typing.Optional[ExpenseStatus] = None
    description: typing.Optional[str] = None
    effective_on: typing.Optional[str] = None
    status_updated_at: typing.Optional[str] = None
    files: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

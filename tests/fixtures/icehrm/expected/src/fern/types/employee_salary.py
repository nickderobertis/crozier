

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EmployeeSalary(UniversalBaseModel):
    """
    A per-employee salary line item (employee + component + amount).
    """

    id: typing.Optional[int] = None
    employee: typing.Optional[int] = pydantic.Field(default=None)
    """
    Employee id.
    """

    component: typing.Optional[int] = pydantic.Field(default=None)
    """
    SalaryComponent id.
    """

    amount: typing.Optional[float] = None
    currency: typing.Optional[int] = pydantic.Field(default=None)
    """
    CurrencyType id.
    """

    pay_frequency: typing.Optional[str] = pydantic.Field(default=None)
    """
    One of Hourly, Daily, Bi Weekly, Weekly, Semi Monthly, Monthly.
    """

    details: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

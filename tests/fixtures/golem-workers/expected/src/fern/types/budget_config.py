

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .allocation_config import AllocationConfig
from .budget_scope import BudgetScope
from .importable_element import ImportableElement
from .payment_config import PaymentConfig


class BudgetConfig(UniversalBaseModel):
    budget: ImportableElement = pydantic.Field()
    """
    Importable Budget class.
            
            Built-in budgets:
              * `golem_workers.budgets.LinearModelBudget`
              * `golem_workers.budgets.AveragePerCpuUsageLinearModelBudget`
            
    """

    payment_config: typing.Optional[PaymentConfig] = pydantic.Field(default=None)
    """
    Payment configuration that will be applied to this budget. Will replace `payment_config` from cluster if defined.
    """

    allocation_config: typing.Optional[AllocationConfig] = pydantic.Field(default=None)
    """
    Allocation configuration that will be applied to this budget. Will replace `allocation_config` from cluster if defined.
    """

    scope: typing.Optional[BudgetScope] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

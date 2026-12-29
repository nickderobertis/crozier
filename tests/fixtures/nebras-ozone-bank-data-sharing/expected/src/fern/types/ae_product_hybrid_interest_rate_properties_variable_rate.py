

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .ae_product_finance_rate_properties import AeProductFinanceRateProperties
from .ae_product_interest_calculation_method_properties import AeProductInterestCalculationMethodProperties
from .ae_product_variable_rate_properties import AeProductVariableRateProperties
from .ae_product_variable_term_properties import AeProductVariableTermProperties


class AeProductHybridInterestRatePropertiesVariableRate(
    AeProductVariableRateProperties,
    AeProductInterestCalculationMethodProperties,
    AeProductFinanceRateProperties,
    AeProductVariableTermProperties,
):
    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

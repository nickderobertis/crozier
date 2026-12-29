

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .ae_product_finance_rate_properties import AeProductFinanceRateProperties
from .ae_product_hybrid_profit_rate_properties_fixed_rate import AeProductHybridProfitRatePropertiesFixedRate
from .ae_product_hybrid_profit_rate_properties_variable_rate import AeProductHybridProfitRatePropertiesVariableRate


class AeProductHybridProfitRateProperties(AeProductFinanceRateProperties):
    """
    Properties of a profit rates with a fixed and variable element
    """

    fixed_rate: typing_extensions.Annotated[
        typing.Optional[AeProductHybridProfitRatePropertiesFixedRate],
        FieldMetadata(alias="FixedRate"),
        pydantic.Field(alias="FixedRate"),
    ] = None
    variable_rate: typing_extensions.Annotated[
        typing.Optional[AeProductHybridProfitRatePropertiesVariableRate],
        FieldMetadata(alias="VariableRate"),
        pydantic.Field(alias="VariableRate"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

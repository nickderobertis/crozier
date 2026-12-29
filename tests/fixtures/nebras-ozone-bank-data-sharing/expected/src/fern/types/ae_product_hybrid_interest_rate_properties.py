

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .ae_product_finance_rate_properties import AeProductFinanceRateProperties
from .ae_product_hybrid_interest_rate_properties_fixed_rate import AeProductHybridInterestRatePropertiesFixedRate
from .ae_product_hybrid_interest_rate_properties_variable_rate import AeProductHybridInterestRatePropertiesVariableRate


class AeProductHybridInterestRateProperties(AeProductFinanceRateProperties):
    """
    Properties of an interest rates with a fixed and variable element
    """

    fixed_rate: typing_extensions.Annotated[
        typing.Optional[AeProductHybridInterestRatePropertiesFixedRate],
        FieldMetadata(alias="FixedRate"),
        pydantic.Field(alias="FixedRate"),
    ] = None
    variable_rate: typing_extensions.Annotated[
        typing.Optional[AeProductHybridInterestRatePropertiesVariableRate],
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



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_product_interest_calculation_method import AeProductInterestCalculationMethod


class AeProductProfitCalculationMethodProperties(UniversalBaseModel):
    profit_calculation_method: typing_extensions.Annotated[
        typing.Optional[AeProductInterestCalculationMethod],
        FieldMetadata(alias="ProfitCalculationMethod"),
        pydantic.Field(alias="ProfitCalculationMethod"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

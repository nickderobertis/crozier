

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_price_info_food_nutrition_facts_nutrition_fact_unit import (
    GeostorePriceInfoFoodNutritionFactsNutritionFactUnit,
)


class GeostorePriceInfoFoodNutritionFactsNutritionFact(UniversalBaseModel):
    """
    This message denotes nutrition information with an upper bound and lower bound range and can be represented by mass unit.
    """

    lower_amount: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="lowerAmount"), pydantic.Field(alias="lowerAmount")
    ] = None
    unit: typing.Optional[GeostorePriceInfoFoodNutritionFactsNutritionFactUnit] = pydantic.Field(default=None)
    """
    Unit of the given nutrition information.
    """

    upper_amount: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="upperAmount"), pydantic.Field(alias="upperAmount")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

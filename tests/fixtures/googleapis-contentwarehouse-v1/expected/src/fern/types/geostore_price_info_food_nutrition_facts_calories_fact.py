

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_price_info_food_nutrition_facts_calories_fact_unit import (
    GeostorePriceInfoFoodNutritionFactsCaloriesFactUnit,
)


class GeostorePriceInfoFoodNutritionFactsCaloriesFact(UniversalBaseModel):
    """
    This message denotes calories information with an upper bound and lower bound range.
    """

    lower_amount: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lowerAmount"), pydantic.Field(alias="lowerAmount")
    ] = None
    unit: typing.Optional[GeostorePriceInfoFoodNutritionFactsCaloriesFactUnit] = pydantic.Field(default=None)
    """
    Unit of the given calories information.
    """

    upper_amount: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="upperAmount"), pydantic.Field(alias="upperAmount")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_price_info_food_nutrition_facts_calories_fact import GeostorePriceInfoFoodNutritionFactsCaloriesFact
from .geostore_price_info_food_nutrition_facts_nutrition_fact import GeostorePriceInfoFoodNutritionFactsNutritionFact


class GeostorePriceInfoFoodNutritionFacts(UniversalBaseModel):
    """
    This message represents nutrition facts for a food dish.
    """

    calories: typing.Optional[GeostorePriceInfoFoodNutritionFactsCaloriesFact] = None
    cholesterol: typing.Optional[GeostorePriceInfoFoodNutritionFactsNutritionFact] = pydantic.Field(default=None)
    """
    Cholesterol information for a given food dish.
    """

    protein: typing.Optional[GeostorePriceInfoFoodNutritionFactsNutritionFact] = pydantic.Field(default=None)
    """
    Protein information for a given food dish.
    """

    sodium: typing.Optional[GeostorePriceInfoFoodNutritionFactsNutritionFact] = pydantic.Field(default=None)
    """
    Sodium information for a given food dish.
    """

    total_carbohydrate: typing_extensions.Annotated[
        typing.Optional[GeostorePriceInfoFoodNutritionFactsNutritionFact],
        FieldMetadata(alias="totalCarbohydrate"),
        pydantic.Field(alias="totalCarbohydrate", description="Carbohydrate information for a given food dish."),
    ] = None
    """
    Carbohydrate information for a given food dish.
    """

    total_fat: typing_extensions.Annotated[
        typing.Optional[GeostorePriceInfoFoodNutritionFactsNutritionFact],
        FieldMetadata(alias="totalFat"),
        pydantic.Field(alias="totalFat", description="Fat information for a given food dish."),
    ] = None
    """
    Fat information for a given food dish.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

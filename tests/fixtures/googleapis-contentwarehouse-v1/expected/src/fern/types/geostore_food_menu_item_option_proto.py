

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_food_menu_item_option_proto_allergen_absent_item import GeostoreFoodMenuItemOptionProtoAllergenAbsentItem
from .geostore_food_menu_item_option_proto_allergen_present_item import (
    GeostoreFoodMenuItemOptionProtoAllergenPresentItem,
)
from .geostore_food_menu_item_option_proto_ingredient import GeostoreFoodMenuItemOptionProtoIngredient
from .geostore_food_menu_item_option_proto_portion_size import GeostoreFoodMenuItemOptionProtoPortionSize
from .geostore_food_menu_item_option_proto_preparation_methods_item import (
    GeostoreFoodMenuItemOptionProtoPreparationMethodsItem,
)
from .geostore_food_menu_item_option_proto_restriction_item import GeostoreFoodMenuItemOptionProtoRestrictionItem
from .geostore_food_menu_item_option_proto_spiciness import GeostoreFoodMenuItemOptionProtoSpiciness
from .geostore_media_item_proto import GeostoreMediaItemProto
from .geostore_price_info_food_nutrition_facts import GeostorePriceInfoFoodNutritionFacts
from .geostore_price_list_name_info_proto import GeostorePriceListNameInfoProto
from .geostore_price_range_proto import GeostorePriceRangeProto


class GeostoreFoodMenuItemOptionProto(UniversalBaseModel):
    """
    Example: the choice of chicken, beef, or tofu for the Thai Basil dish. Each option would have its own name, price, allergen info, etc. Note: This proto stores both food and service items despite the name.
    """

    allergen_absent: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFoodMenuItemOptionProtoAllergenAbsentItem]],
        FieldMetadata(alias="allergenAbsent"),
        pydantic.Field(alias="allergenAbsent"),
    ] = None
    allergen_present: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFoodMenuItemOptionProtoAllergenPresentItem]],
        FieldMetadata(alias="allergenPresent"),
        pydantic.Field(alias="allergenPresent"),
    ] = None
    calories: typing.Optional[int] = None
    ingredients: typing.Optional[typing.List[GeostoreFoodMenuItemOptionProtoIngredient]] = pydantic.Field(default=None)
    """
    Ingredients of the food dish option.
    """

    media: typing.Optional[typing.List[GeostoreMediaItemProto]] = pydantic.Field(default=None)
    """
    Photos of the food dish option.
    """

    name_info: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostorePriceListNameInfoProto]],
        FieldMetadata(alias="nameInfo"),
        pydantic.Field(
            alias="nameInfo",
            description="The repeated name_info field here is for item options with names or descriptions listed in multiple languages. When an item option has no names or descriptions, the size of the repeated field name_info may be 0. For example, when a food menu item does not have multiple options, the item option proto is used only to specify price and nutritional information, so it will not have a name_info field. There should be at most one name_info for any given language.",
        ),
    ] = None
    """
    The repeated name_info field here is for item options with names or descriptions listed in multiple languages. When an item option has no names or descriptions, the size of the repeated field name_info may be 0. For example, when a food menu item does not have multiple options, the item option proto is used only to specify price and nutritional information, so it will not have a name_info field. There should be at most one name_info for any given language.
    """

    nutrition_facts: typing_extensions.Annotated[
        typing.Optional[GeostorePriceInfoFoodNutritionFacts],
        FieldMetadata(alias="nutritionFacts"),
        pydantic.Field(
            alias="nutritionFacts",
            description="Nutrition facts of the food dish option. Note that it also includes calories information with a finer defined unit information.",
        ),
    ] = None
    """
    Nutrition facts of the food dish option. Note that it also includes calories information with a finer defined unit information.
    """

    portion_size: typing_extensions.Annotated[
        typing.Optional[GeostoreFoodMenuItemOptionProtoPortionSize],
        FieldMetadata(alias="portionSize"),
        pydantic.Field(
            alias="portionSize",
            description='Size of the order, represented in units of items. (e.g. 4 "skewers”, 6 "pieces”)',
        ),
    ] = None
    """
    Size of the order, represented in units of items. (e.g. 4 "skewers”, 6 "pieces”)
    """

    preparation_methods: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFoodMenuItemOptionProtoPreparationMethodsItem]],
        FieldMetadata(alias="preparationMethods"),
        pydantic.Field(alias="preparationMethods", description="Methods on how the food dish option is prepared."),
    ] = None
    """
    Methods on how the food dish option is prepared.
    """

    price: typing.Optional[GeostorePriceRangeProto] = pydantic.Field(default=None)
    """
    We use PriceRangeProto here but we expect the lower_price and upper_price to be both set to equal numbers because an option should have a single price. This field is not required because food item prices may be variable depending on season.
    """

    restriction: typing.Optional[typing.List[GeostoreFoodMenuItemOptionProtoRestrictionItem]] = None
    serves_num_people: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="servesNumPeople"),
        pydantic.Field(alias="servesNumPeople", description="Number of people can be served by this food dish option."),
    ] = None
    """
    Number of people can be served by this food dish option.
    """

    spiciness: typing.Optional[GeostoreFoodMenuItemOptionProtoSpiciness] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

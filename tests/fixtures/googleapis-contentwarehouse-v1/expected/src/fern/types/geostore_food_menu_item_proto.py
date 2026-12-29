

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_food_menu_item_option_proto import GeostoreFoodMenuItemOptionProto
from .geostore_price_list_name_info_proto import GeostorePriceListNameInfoProto


class GeostoreFoodMenuItemProto(UniversalBaseModel):
    """
    A food menu item must have a name although it can have multiple names in different languages. Example: Thai Basil. Price for this item is specified in the item_option field. Since the price of an item may be unknown, e.g. seasonal price, there is nothing that requires an item_option to be present in the FoodMenuItemProto.
    """

    item_option: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFoodMenuItemOptionProto]],
        FieldMetadata(alias="itemOption"),
        pydantic.Field(alias="itemOption"),
    ] = None
    name_info: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostorePriceListNameInfoProto]],
        FieldMetadata(alias="nameInfo"),
        pydantic.Field(
            alias="nameInfo", description="The repeated name_info field is for items listed in multiple languages."
        ),
    ] = None
    """
    The repeated name_info field is for items listed in multiple languages.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

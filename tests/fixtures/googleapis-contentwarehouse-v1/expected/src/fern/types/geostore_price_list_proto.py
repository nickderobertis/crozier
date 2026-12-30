

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_price_list_name_info_proto import GeostorePriceListNameInfoProto
from .geostore_price_list_proto_cuisines_item import GeostorePriceListProtoCuisinesItem
from .geostore_price_list_section_proto import GeostorePriceListSectionProto
from .geostore_time_schedule_proto import GeostoreTimeScheduleProto
from .geostore_url_list_proto import GeostoreUrlListProto


class GeostorePriceListProto(UniversalBaseModel):
    """
    A PriceListProto can be used to represent any type of price lists, one of which is a menu of food and drinks. It contains names and descriptions, together with its source URL list if it is extracted or attributed to that URL. The names and descriptions are represented using repeated PriceListNameInfo fields to allow versions in different languages. A PriceListProto may contain multiple sections; in the context of a food menu, this would be multiple menu sections, e.g. for breakfast, lunch, dinner, prix fixe, or dinner for two, etc. At least one menu section must be present. Each section contains a number of items; for food menus, it may be FoodMenuItems defined below. At least one item must be present in each section.
    """

    aggregator_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="aggregatorId"),
        pydantic.Field(
            alias="aggregatorId",
            description="For third party lists, represents the ID of the aggregator which provided this data. Optional.",
        ),
    ] = None
    """
    For third party lists, represents the ID of the aggregator which provided this data. Optional.
    """

    available_time: typing_extensions.Annotated[
        typing.Optional[GeostoreTimeScheduleProto],
        FieldMetadata(alias="availableTime"),
        pydantic.Field(
            alias="availableTime",
            description="The time period when this price list is available. Establishments are not required to give available_time for any given price list, however, when this field is not set, the price list is understood as available any time the establishment is open.",
        ),
    ] = None
    """
    The time period when this price list is available. Establishments are not required to give available_time for any given price list, however, when this field is not set, the price list is understood as available any time the establishment is open.
    """

    cuisines: typing.Optional[typing.List[GeostorePriceListProtoCuisinesItem]] = pydantic.Field(default=None)
    """
    Cuisine information if the location the price lists attached to is an eligible feature for a food menu price list. Cuisine information should also only show up in a food price list.
    """

    name_info: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostorePriceListNameInfoProto]],
        FieldMetadata(alias="nameInfo"),
        pydantic.Field(
            alias="nameInfo",
            description="The repeated name_info field is for price lists listed in multiple languages. When a price list has no names or descriptions, the size of the repeated field name_info may be 0. There should be at most one name_info for any given language.",
        ),
    ] = None
    """
    The repeated name_info field is for price lists listed in multiple languages. When a price list has no names or descriptions, the size of the repeated field name_info may be 0. There should be at most one name_info for any given language.
    """

    section: typing.Optional[typing.List[GeostorePriceListSectionProto]] = pydantic.Field(default=None)
    """
    Each price list may have multiple sections. Note that these sections within the same price list should most times contain only the same type of items for sale, e.g. all sections should usually contain only food items if the enclosing price list is representing food menu. However, sometimes such a requirement may be wrong, for example, McDonald's may sell burgers as well as toys, and the toys may be in its own section. Thus we don't enforce any requirement that all sections contain only the same type of items.
    """

    source_url: typing_extensions.Annotated[
        typing.Optional[GeostoreUrlListProto],
        FieldMetadata(alias="sourceUrl"),
        pydantic.Field(
            alias="sourceUrl",
            description="Where this price list comes from. If set, this must also be a member of the price_list_url field, and represents translations of a single URL.",
        ),
    ] = None
    """
    Where this price list comes from. If set, this must also be a member of the price_list_url field, and represents translations of a single URL.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

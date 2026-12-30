

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_call_to_action_proto import GeostoreCallToActionProto
from .geostore_composable_item_proto import GeostoreComposableItemProto
from .geostore_food_menu_item_proto import GeostoreFoodMenuItemProto
from .geostore_media_item_proto import GeostoreMediaItemProto
from .geostore_price_list_name_info_proto import GeostorePriceListNameInfoProto
from .geostore_price_list_section_proto_item_type_item import GeostorePriceListSectionProtoItemTypeItem


class GeostorePriceListSectionProto(UniversalBaseModel):
    """
    A PriceListSectionProto is used to store a section of a PriceListProto. For example, for a PriceListProto representing a food menu, a PriceListSectionProto represents a menu section. Each PriceListSectionProto contains a repeated list of items for sale; these items can be products or services. Right now every section should contain items of one type.
    """

    call_to_action: typing_extensions.Annotated[
        typing.Optional[GeostoreCallToActionProto],
        FieldMetadata(alias="callToAction"),
        pydantic.Field(alias="callToAction", description="Call to action for the section."),
    ] = None
    """
    Call to action for the section.
    """

    food_item: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFoodMenuItemProto]],
        FieldMetadata(alias="foodItem"),
        pydantic.Field(
            alias="foodItem",
            description="To store food and drink items when the containing PriceListSectionProto is a food menu section.",
        ),
    ] = None
    """
    To store food and drink items when the containing PriceListSectionProto is a food menu section.
    """

    item: typing.Optional[typing.List[GeostoreComposableItemProto]] = pydantic.Field(default=None)
    """
    To store any items when the containing PriceListSectionProto is not food / legacy services.
    """

    item_type: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostorePriceListSectionProtoItemTypeItem]],
        FieldMetadata(alias="itemType"),
        pydantic.Field(alias="itemType", description="This has to have at most one value."),
    ] = None
    """
    This has to have at most one value.
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    The external form of a Google International Identifiers Initiative (III) LanguageCode object. See google3/i18n/identifiers/languagecode.h for details. We place extra restrictions on languages in addition to what the III library requires. See go/geo-schema-reference/feature-properties/languages. When set, represents the language of the section and its items. Any section and item level name infos must match this language. Optional.
    """

    media: typing.Optional[typing.List[GeostoreMediaItemProto]] = pydantic.Field(default=None)
    """
    One or more media items (photos, videos, etc.) describing this section / category.
    """

    name_info: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostorePriceListNameInfoProto]],
        FieldMetadata(alias="nameInfo"),
        pydantic.Field(
            alias="nameInfo",
            description="The repeated name_info field is for price list sections listed in multiple languages. When a price list section has no names or descriptions, the size of the repeated field name_info may be 0. There should be at most one name_info for any given language.",
        ),
    ] = None
    """
    The repeated name_info field is for price list sections listed in multiple languages. When a price list section has no names or descriptions, the size of the repeated field name_info may be 0. There should be at most one name_info for any given language.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_call_to_action_proto import GeostoreCallToActionProto
from .geostore_composable_item_proto_offered import GeostoreComposableItemProtoOffered
from .geostore_composable_item_proto_price_format import GeostoreComposableItemProtoPriceFormat
from .geostore_job_metadata import GeostoreJobMetadata
from .geostore_media_item_proto import GeostoreMediaItemProto
from .geostore_price_list_name_info_proto import GeostorePriceListNameInfoProto
from .geostore_price_range_proto import GeostorePriceRangeProto


class GeostoreComposableItemProto(UniversalBaseModel):
    """
    Generic item proto. This is intended to have only certain aspects filled (e.g. photo only, name + price). Valid combinations of properties are enforced by linters.
    """

    call_to_action: typing_extensions.Annotated[
        typing.Optional[GeostoreCallToActionProto],
        FieldMetadata(alias="callToAction"),
        pydantic.Field(alias="callToAction", description="Call to action for the individual product."),
    ] = None
    """
    Call to action for the individual product.
    """

    job_metadata: typing_extensions.Annotated[
        typing.Optional[GeostoreJobMetadata], FieldMetadata(alias="jobMetadata"), pydantic.Field(alias="jobMetadata")
    ] = None
    media: typing.Optional[typing.List[GeostoreMediaItemProto]] = pydantic.Field(default=None)
    """
    Any photos describing this item.
    """

    name_info: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostorePriceListNameInfoProto]],
        FieldMetadata(alias="nameInfo"),
        pydantic.Field(
            alias="nameInfo",
            description="The repeated name_info field is for price list sections listed in multiple languages. At least one name_info containing id must be specified. There should be at most one name_info for any given language. When representing a job item, there should be exactly one name_info specified.",
        ),
    ] = None
    """
    The repeated name_info field is for price list sections listed in multiple languages. At least one name_info containing id must be specified. There should be at most one name_info for any given language. When representing a job item, there should be exactly one name_info specified.
    """

    offered: typing.Optional[GeostoreComposableItemProtoOffered] = pydantic.Field(default=None)
    """
    Represents if an item is offered at a business. For TYPE_JOB, this represents if this job is offered by the corresponding business
    """

    price: typing.Optional[GeostorePriceRangeProto] = pydantic.Field(default=None)
    """
    Price of the item. There should be at most one price for any given currency.
    """

    price_format: typing_extensions.Annotated[
        typing.Optional[GeostoreComposableItemProtoPriceFormat],
        FieldMetadata(alias="priceFormat"),
        pydantic.Field(
            alias="priceFormat",
            description="Represents which price format is being used by this item, which determines the usage/meaning of the “price” field above. Optional – the default value is legal and safe (represents no price if the “price” field is unset).",
        ),
    ] = None
    """
    Represents which price format is being used by this item, which determines the usage/meaning of the “price” field above. Optional – the default value is legal and safe (represents no price if the “price” field is unset).
    """

    ranking_hint: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="rankingHint"),
        pydantic.Field(
            alias="rankingHint",
            description="Numerical score which can be provided by data sources to indicate preferred item ordering. This is purely a hint – we are not required to followed it if we have a different order we think is better. Higher scores represent items that should be shown more prominently/earlier. Optional.",
        ),
    ] = None
    """
    Numerical score which can be provided by data sources to indicate preferred item ordering. This is purely a hint – we are not required to followed it if we have a different order we think is better. Higher scores represent items that should be shown more prominently/earlier. Optional.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

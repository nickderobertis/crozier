

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_price_info_status import GeostorePriceInfoStatus
from .geostore_price_list_proto import GeostorePriceListProto
from .geostore_url_list_proto import GeostoreUrlListProto


class GeostorePriceInfoProto(UniversalBaseModel):
    price_list: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostorePriceListProto]],
        FieldMetadata(alias="priceList"),
        pydantic.Field(
            alias="priceList",
            description="The actual food menus. This is a repeated field because a restaurant may offer multiple menus, e.g. for different language or for different available time, such as holidays vs non-holidays.",
        ),
    ] = None
    """
    The actual food menus. This is a repeated field because a restaurant may offer multiple menus, e.g. for different language or for different available time, such as holidays vs non-holidays.
    """

    price_list_url: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreUrlListProto]],
        FieldMetadata(alias="priceListUrl"),
        pydantic.Field(
            alias="priceListUrl",
            description="All URLs that give price list information for this establishment. For food menus, this would represent menu_urls. Note that this field is a repeated list of UrlListProtos. Each UrlListProto instance in the list is intended to hold lists of URLs that are translations of the same URL.",
        ),
    ] = None
    """
    All URLs that give price list information for this establishment. For food menus, this would represent menu_urls. Note that this field is a repeated list of UrlListProtos. Each UrlListProto instance in the list is intended to hold lists of URLs that are translations of the same URL.
    """

    status: typing.Optional[GeostorePriceInfoStatus] = pydantic.Field(default=None)
    """
    Message containing metadata about the verified status of the PriceInfo. Only verified listings should be displayed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

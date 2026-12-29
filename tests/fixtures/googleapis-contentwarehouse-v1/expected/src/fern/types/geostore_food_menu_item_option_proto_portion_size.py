

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_price_list_name_info_proto import GeostorePriceListNameInfoProto


class GeostoreFoodMenuItemOptionProtoPortionSize(UniversalBaseModel):
    """
    This message denotes the serving portion size of a food dish.
    """

    quantity: typing.Optional[int] = pydantic.Field(default=None)
    """
    Required.
    """

    unit: typing.Optional[typing.List[GeostorePriceListNameInfoProto]] = pydantic.Field(default=None)
    """
    Required. The repeated name_info field is for the unit in multiple languages.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .goods_data import GoodsData


class GoodsInfoType(UniversalBaseModel):
    """
    Goods information.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Goods ID in the UDS.
    """

    name: str = pydantic.Field()
    """
    Goods name.
    """

    data: GoodsData
    hidden: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is the goods hidden.
    """

    blocked: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is the goods blocked.
    """

    node_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="nodeId"),
        pydantic.Field(alias="nodeId", description="ID of the category in which the product is included."),
    ] = None
    """
    ID of the category in which the product is included.
    """

    image_urls: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="imageUrls"),
        pydantic.Field(alias="imageUrls", description="Array of links to item image."),
    ] = None
    """
    Array of links to item image.
    """

    external_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="externalId"),
        pydantic.Field(alias="externalId", description="External goods identifier."),
    ] = None
    """
    External goods identifier.
    """

    date_created: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="dateCreated"),
        pydantic.Field(alias="dateCreated", description="Date item created."),
    ] = None
    """
    Date item created.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

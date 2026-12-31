

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ProductAttributes(UniversalBaseModel):
    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Product's name
    """

    content: typing.Optional[str] = pydantic.Field(default=None)
    """
    Product's full description content in html format.
    """

    price: typing.Optional[float] = pydantic.Field(default=None)
    """
    Product's price
    """

    stock: typing.Optional[float] = pydantic.Field(default=None)
    """
    Product's stock.
    """

    rate: typing.Optional[float] = pydantic.Field(default=None)
    """
    Product's average rate.
    """

    thumbnails: typing.Optional[typing.List[str]] = None
    category_id: typing.Optional[str] = None
    additional_attributes: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Additional attributes
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Product's creation date
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Product's last update date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

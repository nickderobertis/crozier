

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .category import Category
from .public_status import PublicStatus


class ListingsQueryParams(UniversalBaseModel):
    search: typing.Optional[str] = None
    category: typing.Optional[Category] = None
    public_status: typing_extensions.Annotated[
        typing.Optional[PublicStatus], FieldMetadata(alias="publicStatus"), pydantic.Field(alias="publicStatus")
    ] = None
    delivery_method: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="deliveryMethod"), pydantic.Field(alias="deliveryMethod")
    ] = None
    min_price: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="minPrice"), pydantic.Field(alias="minPrice")
    ] = None
    max_price: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="maxPrice"), pydantic.Field(alias="maxPrice")
    ] = None
    min_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="minDate"), pydantic.Field(alias="minDate")
    ] = None
    max_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="maxDate"), pydantic.Field(alias="maxDate")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

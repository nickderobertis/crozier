

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .json_ld_context import JsonLdContext


class TextProduct(UniversalBaseModel):
    context: typing_extensions.Annotated[
        typing.Optional[JsonLdContext], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ] = None
    id: typing_extensions.Annotated[typing.Optional[str], FieldMetadata(alias="@id"), pydantic.Field(alias="@id")] = (
        None
    )
    id: typing.Optional[str] = None
    wmo_collective_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="wmoCollectiveId"), pydantic.Field(alias="wmoCollectiveId")
    ] = None
    issuing_office: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="issuingOffice"), pydantic.Field(alias="issuingOffice")
    ] = None
    issuance_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="issuanceTime"), pydantic.Field(alias="issuanceTime")
    ] = None
    product_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="productCode"), pydantic.Field(alias="productCode")
    ] = None
    product_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="productName"), pydantic.Field(alias="productName")
    ] = None
    product_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="productText"), pydantic.Field(alias="productText")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

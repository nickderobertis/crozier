

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_search import ImageSearch
from .web_search import WebSearch


class SearchTypes(UniversalBaseModel):
    """
    Different types of search that can be enabled on the GoogleSearch tool.
    """

    web_search: typing_extensions.Annotated[
        typing.Optional[WebSearch],
        FieldMetadata(alias="webSearch"),
        pydantic.Field(
            alias="webSearch",
            description="Optional. Setting this field enables web search. Only text results are returned.",
        ),
    ] = None
    """
    Optional. Setting this field enables web search. Only text results are returned.
    """

    image_search: typing_extensions.Annotated[
        typing.Optional[ImageSearch],
        FieldMetadata(alias="imageSearch"),
        pydantic.Field(
            alias="imageSearch",
            description="Optional. Setting this field enables image search. Image bytes are returned.",
        ),
    ] = None
    """
    Optional. Setting this field enables image search. Image bytes are returned.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

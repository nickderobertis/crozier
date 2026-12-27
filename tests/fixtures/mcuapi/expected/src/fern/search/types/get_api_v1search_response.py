

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.resource_links import ResourceLinks
from .get_api_v1search_response_data_item import GetApiV1SearchResponseDataItem


class GetApiV1SearchResponse(UniversalBaseModel):
    data: typing.Optional[typing.List[GetApiV1SearchResponseDataItem]] = None
    total: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total of hits matching the query
    """

    page: typing.Optional[int] = pydantic.Field(default=None)
    """
    Current page (1 when not paginated)
    """

    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    Items per page (present only when the limit query param is used)
    """

    links: typing_extensions.Annotated[
        typing.Optional[ResourceLinks],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links",
            description="Collection links: self, first, last, and prev/next when applicable. All original query params are preserved.",
        ),
    ] = None
    """
    Collection links: self, first, last, and prev/next when applicable. All original query params are preserved.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

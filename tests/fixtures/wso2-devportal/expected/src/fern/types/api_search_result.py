

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .api_business_information import ApiBusinessInformation
from .search_result import SearchResult


class ApiSearchResult(SearchResult):
    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A brief description about the API
    """

    context: typing.Optional[str] = pydantic.Field(default=None)
    """
    A string that represents the context of the user's request
    """

    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    The version of the API
    """

    provider: typing.Optional[str] = pydantic.Field(default=None)
    """
    If the provider value is notgiven, the user invoking the API will be used as the provider.
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    This describes in which status of the lifecycle the API is
    """

    thumbnail_uri: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="thumbnailUri"), pydantic.Field(alias="thumbnailUri")
    ] = None
    business_information: typing_extensions.Annotated[
        typing.Optional[ApiBusinessInformation],
        FieldMetadata(alias="businessInformation"),
        pydantic.Field(alias="businessInformation"),
    ] = None
    avg_rating: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="avgRating"),
        pydantic.Field(alias="avgRating", description="Average rating of the API"),
    ] = None
    """
    Average rating of the API
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

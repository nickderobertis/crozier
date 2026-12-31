

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .pagination import Pagination
from .rating import Rating


class RatingList(UniversalBaseModel):
    avg_rating: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="avgRating"),
        pydantic.Field(alias="avgRating", description="Average Rating of the API"),
    ] = None
    """
    Average Rating of the API
    """

    user_rating: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="userRating"),
        pydantic.Field(alias="userRating", description="Rating given by the user"),
    ] = None
    """
    Rating given by the user
    """

    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of Subscriber Ratings returned.
    """

    list_: typing_extensions.Annotated[
        typing.Optional[typing.List[Rating]], FieldMetadata(alias="list"), pydantic.Field(alias="list")
    ] = None
    pagination: typing.Optional[Pagination] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

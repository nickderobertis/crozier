

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RecommendedApi(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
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

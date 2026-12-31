

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Rating(UniversalBaseModel):
    rating_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ratingId"), pydantic.Field(alias="ratingId")
    ] = None
    api_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="apiId"), pydantic.Field(alias="apiId")
    ] = None
    rated_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ratedBy"), pydantic.Field(alias="ratedBy")
    ] = None
    rating: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

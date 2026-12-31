

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SearchResult(UniversalBaseModel):
    track_id: typing_extensions.Annotated[int, FieldMetadata(alias="trackId"), pydantic.Field(alias="trackId")]
    track_name: typing_extensions.Annotated[str, FieldMetadata(alias="trackName"), pydantic.Field(alias="trackName")]
    seller_name: typing_extensions.Annotated[str, FieldMetadata(alias="sellerName"), pydantic.Field(alias="sellerName")]
    bundle_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bundleId"), pydantic.Field(alias="bundleId")
    ] = None
    artwork_url: typing_extensions.Annotated[str, FieldMetadata(alias="artworkUrl"), pydantic.Field(alias="artworkUrl")]
    url: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

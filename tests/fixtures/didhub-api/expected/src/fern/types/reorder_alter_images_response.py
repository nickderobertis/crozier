

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ReorderAlterImagesResponse(UniversalBaseModel):
    success: typing.Optional[bool] = None
    image_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="imageIds"), pydantic.Field(alias="imageIds")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

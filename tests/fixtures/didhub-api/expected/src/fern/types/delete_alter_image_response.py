

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DeleteAlterImageResponse(UniversalBaseModel):
    success: typing.Optional[bool] = None
    remaining_images: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="remainingImages"),
        pydantic.Field(alias="remainingImages"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

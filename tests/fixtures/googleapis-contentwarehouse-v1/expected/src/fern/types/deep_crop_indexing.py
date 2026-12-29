

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DeepCropIndexing(UniversalBaseModel):
    crop_bytes: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cropBytes"),
        pydantic.Field(
            alias="cropBytes",
            description="Compact representation for indexing, see creatism::CropBitmap for details on the packing format.",
        ),
    ] = None
    """
    Compact representation for indexing, see creatism::CropBitmap for details on the packing format.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

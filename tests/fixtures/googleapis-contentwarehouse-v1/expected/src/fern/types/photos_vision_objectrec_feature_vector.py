

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PhotosVisionObjectrecFeatureVector(UniversalBaseModel):
    float_data: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="floatData"),
        pydantic.Field(alias="floatData", description="For single precision floating point data"),
    ] = None
    """
    For single precision floating point data
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

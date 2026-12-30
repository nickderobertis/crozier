

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PhotosVisionObjectrecQuantizedFeatureVector(UniversalBaseModel):
    """
    Quantized/compressed feature vector (8 bit per value). Can be decoded by multiplying data_factor to each data byte.
    """

    data: typing.Optional[str] = None
    data_factor: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="dataFactor"), pydantic.Field(alias="dataFactor")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .drishti_feature_set_data_sequence import DrishtiFeatureSetDataSequence


class ImageRepositoryAmarnaSignalsBlob(UniversalBaseModel):
    frame_features: typing_extensions.Annotated[
        typing.Optional[DrishtiFeatureSetDataSequence],
        FieldMetadata(alias="frameFeatures"),
        pydantic.Field(alias="frameFeatures"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

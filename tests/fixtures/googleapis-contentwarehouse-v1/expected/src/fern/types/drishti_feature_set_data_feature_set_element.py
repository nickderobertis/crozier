

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .drishti_compressed_feature import DrishtiCompressedFeature
from .drishti_dense_feature_data import DrishtiDenseFeatureData
from .drishti_indexed_feature_data import DrishtiIndexedFeatureData
from .drishti_quantized_byte_dense_feature_data import DrishtiQuantizedByteDenseFeatureData
from .drishti_quantized_byte_indexed_feature_data import DrishtiQuantizedByteIndexedFeatureData
from .drishti_quantized_dense_feature_data import DrishtiQuantizedDenseFeatureData
from .drishti_sparse_feature_data import DrishtiSparseFeatureData


class DrishtiFeatureSetDataFeatureSetElement(UniversalBaseModel):
    """
    A FeatureSetElement stores the features coming from a single group.
    """

    compressed: typing.Optional[DrishtiCompressedFeature] = None
    dense: typing.Optional[DrishtiDenseFeatureData] = None
    indexed: typing.Optional[DrishtiIndexedFeatureData] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A name for the feature group: example "AUDIO", "VIDEO", "OCR", etc.
    """

    quantized: typing.Optional[DrishtiQuantizedDenseFeatureData] = None
    quantized_byte_dense: typing_extensions.Annotated[
        typing.Optional[DrishtiQuantizedByteDenseFeatureData],
        FieldMetadata(alias="quantizedByteDense"),
        pydantic.Field(alias="quantizedByteDense"),
    ] = None
    quantized_byte_indexed: typing_extensions.Annotated[
        typing.Optional[DrishtiQuantizedByteIndexedFeatureData],
        FieldMetadata(alias="quantizedByteIndexed"),
        pydantic.Field(alias="quantizedByteIndexed"),
    ] = None
    sparse: typing.Optional[DrishtiSparseFeatureData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .gpu_info_recommendation import GpuInfoRecommendation


class GpuInfo(UniversalBaseModel):
    has_nvidia: typing_extensions.Annotated[bool, FieldMetadata(alias="hasNvidia"), pydantic.Field(alias="hasNvidia")]
    gpu_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gpuName"), pydantic.Field(alias="gpuName")
    ] = None
    cuda_runtime: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="cudaRuntime"), pydantic.Field(alias="cudaRuntime")
    ] = None
    onnx_package: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="onnxPackage"), pydantic.Field(alias="onnxPackage")
    ] = None
    onnx_providers: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="onnxProviders"), pydantic.Field(alias="onnxProviders")
    ]
    onnx_gpu_active: typing_extensions.Annotated[
        bool, FieldMetadata(alias="onnxGpuActive"), pydantic.Field(alias="onnxGpuActive")
    ]
    torch_cuda: typing_extensions.Annotated[bool, FieldMetadata(alias="torchCuda"), pydantic.Field(alias="torchCuda")]
    recommendation: GpuInfoRecommendation

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

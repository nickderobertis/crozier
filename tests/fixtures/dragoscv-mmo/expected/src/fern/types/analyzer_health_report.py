

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .gpu_info import GpuInfo


class AnalyzerHealthReport(UniversalBaseModel):
    ok: bool
    python_path: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="pythonPath"), pydantic.Field(alias="pythonPath")
    ] = None
    python_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="pythonVersion"), pydantic.Field(alias="pythonVersion")
    ] = None
    python_executable: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="pythonExecutable"), pydantic.Field(alias="pythonExecutable")
    ] = None
    available: typing.Optional[typing.Dict[str, bool]] = None
    gpu: typing.Optional[GpuInfo] = None
    reason: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

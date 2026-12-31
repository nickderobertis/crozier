

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ReleaseWorkflowUploadMetadata(UniversalBaseModel):
    anime: typing.Optional[bool] = None
    commentary: typing.Optional[bool] = None
    distributor: typing.Optional[str] = None
    original_language: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="originalLanguage"), pydantic.Field(alias="originalLanguage")
    ] = None
    personal_release: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="personalRelease"), pydantic.Field(alias="personalRelease")
    ] = None
    stream_optimized: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="streamOptimized"), pydantic.Field(alias="streamOptimized")
    ] = None
    web_dv: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="webDv"), pydantic.Field(alias="webDv")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

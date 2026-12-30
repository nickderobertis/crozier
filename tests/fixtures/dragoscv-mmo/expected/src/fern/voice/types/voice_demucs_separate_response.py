

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class VoiceDemucsSeparateResponse(UniversalBaseModel):
    job_id: typing_extensions.Annotated[str, FieldMetadata(alias="jobId"), pydantic.Field(alias="jobId")]
    output_dir: typing_extensions.Annotated[str, FieldMetadata(alias="outputDir"), pydantic.Field(alias="outputDir")]
    stems: typing.Dict[str, str] = pydantic.Field()
    """
    Stem name to path relative to `outputDir`.
    """

    sample_rate: typing_extensions.Annotated[int, FieldMetadata(alias="sampleRate"), pydantic.Field(alias="sampleRate")]
    model: str
    download_base: typing_extensions.Annotated[
        str, FieldMetadata(alias="downloadBase"), pydantic.Field(alias="downloadBase")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

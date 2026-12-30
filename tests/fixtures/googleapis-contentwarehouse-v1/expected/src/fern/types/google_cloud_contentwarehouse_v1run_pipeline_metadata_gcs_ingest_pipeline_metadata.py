

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudContentwarehouseV1RunPipelineMetadataGcsIngestPipelineMetadata(UniversalBaseModel):
    """
    The metadata message for GcsIngest pipeline.
    """

    input_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inputPath"),
        pydantic.Field(
            alias="inputPath", description="The input Cloud Storage folder in this pipeline. Format: `gs:///`."
        ),
    ] = None
    """
    The input Cloud Storage folder in this pipeline. Format: `gs:///`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

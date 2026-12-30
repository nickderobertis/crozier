

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudContentwarehouseV1RunPipelineMetadataExportToCdwPipelineMetadata(UniversalBaseModel):
    """
    The metadata message for Export-to-CDW pipeline.
    """

    doc_ai_dataset: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="docAiDataset"),
        pydantic.Field(alias="docAiDataset", description="The output CDW dataset resource name."),
    ] = None
    """
    The output CDW dataset resource name.
    """

    documents: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The input list of all the resource names of the documents to be exported.
    """

    output_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="outputPath"),
        pydantic.Field(alias="outputPath", description="The output Cloud Storage folder in this pipeline."),
    ] = None
    """
    The output Cloud Storage folder in this pipeline.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

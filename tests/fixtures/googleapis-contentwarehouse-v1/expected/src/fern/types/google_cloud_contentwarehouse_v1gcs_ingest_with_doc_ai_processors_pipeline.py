

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1ingest_pipeline_config import GoogleCloudContentwarehouseV1IngestPipelineConfig
from .google_cloud_contentwarehouse_v1processor_info import GoogleCloudContentwarehouseV1ProcessorInfo


class GoogleCloudContentwarehouseV1GcsIngestWithDocAiProcessorsPipeline(UniversalBaseModel):
    """
    The configuration of the Cloud Storage Ingestion with DocAI Processors pipeline.
    """

    extract_processor_infos: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudContentwarehouseV1ProcessorInfo]],
        FieldMetadata(alias="extractProcessorInfos"),
        pydantic.Field(
            alias="extractProcessorInfos",
            description="The extract processors information. One matched extract processor will be used to process documents based on the classify processor result. If no classify processor is specified, the first extract processor will be used.",
        ),
    ] = None
    """
    The extract processors information. One matched extract processor will be used to process documents based on the classify processor result. If no classify processor is specified, the first extract processor will be used.
    """

    input_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inputPath"),
        pydantic.Field(
            alias="inputPath",
            description="The input Cloud Storage folder. All files under this folder will be imported to Document Warehouse. Format: `gs:///`.",
        ),
    ] = None
    """
    The input Cloud Storage folder. All files under this folder will be imported to Document Warehouse. Format: `gs:///`.
    """

    pipeline_config: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1IngestPipelineConfig],
        FieldMetadata(alias="pipelineConfig"),
        pydantic.Field(
            alias="pipelineConfig",
            description="Optional. The config for the Cloud Storage Ingestion with DocAI Processors pipeline. It provides additional customization options to run the pipeline and can be skipped if it is not applicable.",
        ),
    ] = None
    """
    Optional. The config for the Cloud Storage Ingestion with DocAI Processors pipeline. It provides additional customization options to run the pipeline and can be skipped if it is not applicable.
    """

    processor_results_folder_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="processorResultsFolderPath"),
        pydantic.Field(
            alias="processorResultsFolderPath",
            description="The Cloud Storage folder path used to store the raw results from processors. Format: `gs:///`.",
        ),
    ] = None
    """
    The Cloud Storage folder path used to store the raw results from processors. Format: `gs:///`.
    """

    skip_ingested_documents: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="skipIngestedDocuments"),
        pydantic.Field(
            alias="skipIngestedDocuments",
            description='The flag whether to skip ingested documents. If it is set to true, documents in Cloud Storage contains key "status" with value "status=ingested" in custom metadata will be skipped to ingest.',
        ),
    ] = None
    """
    The flag whether to skip ingested documents. If it is set to true, documents in Cloud Storage contains key "status" with value "status=ingested" in custom metadata will be skipped to ingest.
    """

    split_classify_processor_info: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1ProcessorInfo],
        FieldMetadata(alias="splitClassifyProcessorInfo"),
        pydantic.Field(
            alias="splitClassifyProcessorInfo",
            description="The split and classify processor information. The split and classify result will be used to find a matched extract processor.",
        ),
    ] = None
    """
    The split and classify processor information. The split and classify result will be used to find a matched extract processor.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

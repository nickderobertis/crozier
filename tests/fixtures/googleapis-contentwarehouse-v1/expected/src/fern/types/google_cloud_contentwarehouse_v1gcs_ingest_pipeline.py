

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1ingest_pipeline_config import GoogleCloudContentwarehouseV1IngestPipelineConfig


class GoogleCloudContentwarehouseV1GcsIngestPipeline(UniversalBaseModel):
    """
    The configuration of the Cloud Storage Ingestion pipeline.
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
            description="Optional. The config for the Cloud Storage Ingestion pipeline. It provides additional customization options to run the pipeline and can be skipped if it is not applicable.",
        ),
    ] = None
    """
    Optional. The config for the Cloud Storage Ingestion pipeline. It provides additional customization options to run the pipeline and can be skipped if it is not applicable.
    """

    processor_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="processorType"),
        pydantic.Field(
            alias="processorType",
            description="The Doc AI processor type name. Only used when the format of ingested files is Doc AI Document proto format.",
        ),
    ] = None
    """
    The Doc AI processor type name. Only used when the format of ingested files is Doc AI Document proto format.
    """

    schema_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="schemaName"),
        pydantic.Field(
            alias="schemaName",
            description="The Document Warehouse schema resource name. All documents processed by this pipeline will use this schema. Format: projects/{project_number}/locations/{location}/documentSchemas/{document_schema_id}.",
        ),
    ] = None
    """
    The Document Warehouse schema resource name. All documents processed by this pipeline will use this schema. Format: projects/{project_number}/locations/{location}/documentSchemas/{document_schema_id}.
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

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

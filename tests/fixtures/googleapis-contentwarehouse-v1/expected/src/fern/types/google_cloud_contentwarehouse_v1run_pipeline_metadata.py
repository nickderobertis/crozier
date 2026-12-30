

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1run_pipeline_metadata_export_to_cdw_pipeline_metadata import (
    GoogleCloudContentwarehouseV1RunPipelineMetadataExportToCdwPipelineMetadata,
)
from .google_cloud_contentwarehouse_v1run_pipeline_metadata_gcs_ingest_pipeline_metadata import (
    GoogleCloudContentwarehouseV1RunPipelineMetadataGcsIngestPipelineMetadata,
)
from .google_cloud_contentwarehouse_v1run_pipeline_metadata_individual_document_status import (
    GoogleCloudContentwarehouseV1RunPipelineMetadataIndividualDocumentStatus,
)
from .google_cloud_contentwarehouse_v1run_pipeline_metadata_process_with_doc_ai_pipeline_metadata import (
    GoogleCloudContentwarehouseV1RunPipelineMetadataProcessWithDocAiPipelineMetadata,
)
from .google_cloud_contentwarehouse_v1user_info import GoogleCloudContentwarehouseV1UserInfo


class GoogleCloudContentwarehouseV1RunPipelineMetadata(UniversalBaseModel):
    """
    Metadata message of RunPipeline method.
    """

    export_to_cdw_pipeline_metadata: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1RunPipelineMetadataExportToCdwPipelineMetadata],
        FieldMetadata(alias="exportToCdwPipelineMetadata"),
        pydantic.Field(
            alias="exportToCdwPipelineMetadata", description="The pipeline metadata for Export-to-CDW pipeline."
        ),
    ] = None
    """
    The pipeline metadata for Export-to-CDW pipeline.
    """

    failed_file_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="failedFileCount"),
        pydantic.Field(
            alias="failedFileCount", description="Number of files that have failed at some point in the pipeline."
        ),
    ] = None
    """
    Number of files that have failed at some point in the pipeline.
    """

    gcs_ingest_pipeline_metadata: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1RunPipelineMetadataGcsIngestPipelineMetadata],
        FieldMetadata(alias="gcsIngestPipelineMetadata"),
        pydantic.Field(alias="gcsIngestPipelineMetadata", description="The pipeline metadata for GcsIngest pipeline."),
    ] = None
    """
    The pipeline metadata for GcsIngest pipeline.
    """

    individual_document_statuses: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudContentwarehouseV1RunPipelineMetadataIndividualDocumentStatus]],
        FieldMetadata(alias="individualDocumentStatuses"),
        pydantic.Field(
            alias="individualDocumentStatuses", description="The list of response details of each document."
        ),
    ] = None
    """
    The list of response details of each document.
    """

    process_with_doc_ai_pipeline_metadata: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1RunPipelineMetadataProcessWithDocAiPipelineMetadata],
        FieldMetadata(alias="processWithDocAiPipelineMetadata"),
        pydantic.Field(
            alias="processWithDocAiPipelineMetadata",
            description="The pipeline metadata for Process-with-DocAi pipeline.",
        ),
    ] = None
    """
    The pipeline metadata for Process-with-DocAi pipeline.
    """

    total_file_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalFileCount"),
        pydantic.Field(alias="totalFileCount", description="Number of files that were processed by the pipeline."),
    ] = None
    """
    Number of files that were processed by the pipeline.
    """

    user_info: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1UserInfo],
        FieldMetadata(alias="userInfo"),
        pydantic.Field(alias="userInfo", description="User unique identification and groups information."),
    ] = None
    """
    User unique identification and groups information.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1processor_info import GoogleCloudContentwarehouseV1ProcessorInfo


class GoogleCloudContentwarehouseV1ProcessWithDocAiPipeline(UniversalBaseModel):
    """
    The configuration of processing documents in Document Warehouse with DocAi processors pipeline.
    """

    documents: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The list of all the resource names of the documents to be processed. Format: projects/{project_number}/locations/{location}/documents/{document_id}.
    """

    export_folder_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="exportFolderPath"),
        pydantic.Field(
            alias="exportFolderPath",
            description="The Cloud Storage folder path used to store the exported documents before being sent to CDW. Format: `gs:///`.",
        ),
    ] = None
    """
    The Cloud Storage folder path used to store the exported documents before being sent to CDW. Format: `gs:///`.
    """

    processor_info: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1ProcessorInfo],
        FieldMetadata(alias="processorInfo"),
        pydantic.Field(alias="processorInfo", description="The CDW processor information."),
    ] = None
    """
    The CDW processor information.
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

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

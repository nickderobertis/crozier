

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudContentwarehouseV1ExportToCdwPipeline(UniversalBaseModel):
    """
    The configuration of exporting documents from the Document Warehouse to CDW pipeline.
    """

    doc_ai_dataset: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="docAiDataset"),
        pydantic.Field(
            alias="docAiDataset",
            description="Optional. The CDW dataset resource name. This field is optional. If not set, the documents will be exported to Cloud Storage only. Format: projects/{project}/locations/{location}/processors/{processor}/dataset",
        ),
    ] = None
    """
    Optional. The CDW dataset resource name. This field is optional. If not set, the documents will be exported to Cloud Storage only. Format: projects/{project}/locations/{location}/processors/{processor}/dataset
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

    training_split_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="trainingSplitRatio"),
        pydantic.Field(
            alias="trainingSplitRatio",
            description="Ratio of training dataset split. When importing into Document AI Workbench, documents will be automatically split into training and test split category with the specified ratio. This field is required if doc_ai_dataset is set.",
        ),
    ] = None
    """
    Ratio of training dataset split. When importing into Document AI Workbench, documents will be automatically split into training and test split category with the specified ratio. This field is required if doc_ai_dataset is set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

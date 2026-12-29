

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1processor_info import GoogleCloudContentwarehouseV1ProcessorInfo


class GoogleCloudContentwarehouseV1RunPipelineMetadataProcessWithDocAiPipelineMetadata(UniversalBaseModel):
    """
    The metadata message for Process-with-DocAi pipeline.
    """

    documents: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The input list of all the resource names of the documents to be processed.
    """

    processor_info: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1ProcessorInfo],
        FieldMetadata(alias="processorInfo"),
        pydantic.Field(alias="processorInfo", description="The DocAI processor to process the documents with."),
    ] = None
    """
    The DocAI processor to process the documents with.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

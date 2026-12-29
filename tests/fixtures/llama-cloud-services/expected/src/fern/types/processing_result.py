

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .batch_job_type import BatchJobType
from .processing_result_job_config import ProcessingResultJobConfig
from .processing_result_metadata import ProcessingResultMetadata


class ProcessingResult(UniversalBaseModel):
    """
    A processing result with lineage information.
    """

    result_id: str = pydantic.Field()
    """
    Unique identifier for this result
    """

    item_id: str = pydantic.Field()
    """
    Source item that was processed
    """

    job_type: BatchJobType = pydantic.Field()
    """
    Type of processing performed
    """

    job_config: ProcessingResultJobConfig = pydantic.Field()
    """
    Job configuration used for processing
    """

    parameters_hash: str = pydantic.Field()
    """
    Hash of parameters for deduplication
    """

    output_s3path: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="output_s3_path"),
        pydantic.Field(alias="output_s3_path", description="S3 location of processing output"),
    ]
    """
    S3 location of processing output
    """

    output_metadata: typing.Optional[ProcessingResultMetadata] = pydantic.Field(default=None)
    """
    Summary statistics about the output
    """

    processed_at: dt.datetime = pydantic.Field()
    """
    When this processing occurred
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

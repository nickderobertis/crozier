

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .batch_completions_job_status import BatchCompletionsJobStatus
from .batch_completions_model_config import BatchCompletionsModelConfig


class UpdateBatchCompletionsV2Response(UniversalBaseModel):
    job_id: str
    input_data_path: typing.Optional[str] = pydantic.Field(default=None)
    """
    Path to the input file. The input file should be a JSON file of type List[CreateBatchCompletionsRequestContent].
    """

    output_data_path: str = pydantic.Field()
    """
    Path to the output file. The output file will be a JSON file of type List[CompletionOutput].
    """

    model_config_: typing_extensions.Annotated[
        BatchCompletionsModelConfig,
        FieldMetadata(alias="model_config"),
        pydantic.Field(
            alias="model_config",
            description="Model configuration for the batch inference. Hardware configurations are inferred.",
        ),
    ]
    """
    Model configuration for the batch inference. Hardware configurations are inferred.
    """

    priority: typing.Optional[str] = pydantic.Field(default=None)
    """
    Priority of the batch inference job. Default to None.
    """

    status: BatchCompletionsJobStatus
    created_at: str
    expires_at: str
    completed_at: typing.Optional[str] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    success: bool = pydantic.Field()
    """
    Whether the update was successful
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

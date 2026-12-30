

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_lumos_processor_info_processor_name import AssistantLogsLumosProcessorInfoProcessorName


class AssistantLogsLumosProcessorInfo(UniversalBaseModel):
    devices_after_run: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="devicesAfterRun"),
        pydantic.Field(alias="devicesAfterRun", description="Number of candidate devices after this stage is run."),
    ] = None
    """
    Number of candidate devices after this stage is run.
    """

    devices_before_run: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="devicesBeforeRun"),
        pydantic.Field(alias="devicesBeforeRun", description="Number of candidate devices before this stage is run."),
    ] = None
    """
    Number of candidate devices before this stage is run.
    """

    processor_name: typing_extensions.Annotated[
        typing.Optional[AssistantLogsLumosProcessorInfoProcessorName],
        FieldMetadata(alias="processorName"),
        pydantic.Field(alias="processorName", description="Name of the processor for this stage."),
    ] = None
    """
    Name of the processor for this stage.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

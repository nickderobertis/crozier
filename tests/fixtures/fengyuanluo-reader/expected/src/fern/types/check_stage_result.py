

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .check_failure_code import CheckFailureCode
from .check_stage_flow import CheckStageFlow
from .check_stage_name import CheckStageName
from .check_task_item_status import CheckTaskItemStatus


class CheckStageResult(UniversalBaseModel):
    flow: CheckStageFlow
    stage: CheckStageName
    status: CheckTaskItemStatus
    failure_code: typing_extensions.Annotated[
        typing.Optional[CheckFailureCode], FieldMetadata(alias="failureCode"), pydantic.Field(alias="failureCode")
    ] = None
    failure_class: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="failureClass"), pydantic.Field(alias="failureClass")
    ] = None
    message: typing.Optional[str] = None
    elapsed_ms: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="elapsedMs"), pydantic.Field(alias="elapsedMs")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

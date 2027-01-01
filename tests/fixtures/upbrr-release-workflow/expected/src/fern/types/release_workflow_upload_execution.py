

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .release_workflow_prepared_release_mode import ReleaseWorkflowPreparedReleaseMode
from .release_workflow_upload_mode import ReleaseWorkflowUploadMode


class ReleaseWorkflowUploadExecution(UniversalBaseModel):
    mode: typing.Optional[ReleaseWorkflowUploadMode] = None
    prepared_release: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowPreparedReleaseMode],
        FieldMetadata(alias="preparedRelease"),
        pydantic.Field(alias="preparedRelease"),
    ] = None
    run_log_level: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="runLogLevel"), pydantic.Field(alias="runLogLevel")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

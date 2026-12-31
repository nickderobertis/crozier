

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.upload_result_id import UploadResultId
from ...types.workflow_revision import WorkflowRevision


class RetryWorkflowUploadsRequestRetryResult(UniversalBaseModel):
    id: typing.Optional[UploadResultId] = pydantic.Field(default=None)
    """
    Server supplied from the {resultId} path parameter; compatibility values are accepted but ignored.
    """

    revision: WorkflowRevision

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

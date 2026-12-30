

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .artifact import Artifact
from .output_check import OutputCheck
from .result_manifest_archive import ResultManifestArchive
from .result_manifest_result import ResultManifestResult
from .result_manifest_status import ResultManifestStatus
from .result_run import ResultRun
from .result_view import ResultView
from .storyboard import Storyboard
from .task_id import TaskId


class ResultManifest(UniversalBaseModel):
    schema_version: int
    task_id: TaskId
    task_type: str
    created_at: dt.datetime
    status: ResultManifestStatus
    terminal: bool
    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    Sanitized terminal failure message when status is failed.
    """

    run: ResultRun
    output_check: OutputCheck
    limitations: typing.List[str]
    views: typing.List[ResultView]
    artifacts: typing.List[Artifact]
    result: ResultManifestResult
    storyboard: typing.Optional[Storyboard] = None
    outcome: typing.Optional[str] = pydantic.Field(default=None)
    """
    Runner-owned standardized aggregate outcome; PARTIAL_SUCCESS remains a finished task.
    """

    work_items: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    progress: typing.Optional[typing.Dict[str, typing.Any]] = None
    total_size: int
    archive: ResultManifestArchive

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

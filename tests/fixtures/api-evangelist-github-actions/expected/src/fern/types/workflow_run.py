

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .minimal_repository import MinimalRepository
from .simple_commit import SimpleCommit
from .simple_user import SimpleUser
from .workflow_run_conclusion import WorkflowRunConclusion
from .workflow_run_status import WorkflowRunStatus


class WorkflowRun(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID of the workflow run.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the workflow run.
    """

    node_id: typing.Optional[str] = None
    head_branch: typing.Optional[str] = None
    head_sha: typing.Optional[str] = pydantic.Field(default=None)
    """
    The SHA of the head commit that points to the version of the workflow being run.
    """

    path: typing.Optional[str] = None
    display_title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the workflow run displayed in the UI.
    """

    run_number: typing.Optional[int] = pydantic.Field(default=None)
    """
    The auto incrementing run number for the workflow run.
    """

    run_attempt: typing.Optional[int] = pydantic.Field(default=None)
    """
    Attempt number of the run, 1 for first attempt and higher if the workflow was re-run.
    """

    event: typing.Optional[str] = pydantic.Field(default=None)
    """
    The event that triggered the workflow run.
    """

    status: typing.Optional[WorkflowRunStatus] = None
    conclusion: typing.Optional[WorkflowRunConclusion] = None
    workflow_id: typing.Optional[int] = None
    url: typing.Optional[str] = None
    html_url: typing.Optional[str] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    run_started_at: typing.Optional[dt.datetime] = None
    jobs_url: typing.Optional[str] = None
    logs_url: typing.Optional[str] = None
    artifacts_url: typing.Optional[str] = None
    cancel_url: typing.Optional[str] = None
    rerun_url: typing.Optional[str] = None
    workflow_url: typing.Optional[str] = None
    actor: typing.Optional[SimpleUser] = None
    triggering_actor: typing.Optional[SimpleUser] = None
    repository: typing.Optional[MinimalRepository] = None
    head_repository: typing.Optional[MinimalRepository] = None
    head_commit: typing.Optional[SimpleCommit] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .workflow_state import WorkflowState


class Workflow(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unique identifier of the workflow.
    """

    node_id: typing.Optional[str] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the workflow.
    """

    path: typing.Optional[str] = pydantic.Field(default=None)
    """
    The path of the workflow file relative to the root of the repository.
    """

    state: typing.Optional[WorkflowState] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    url: typing.Optional[str] = None
    html_url: typing.Optional[str] = None
    badge_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .status_enum import StatusEnum


class TaskList(UniversalBaseModel):
    id: typing.Optional[str] = None
    agent_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the browser-use agent to use for this task.
    """

    prompt: typing.Optional[str] = None
    output_schema: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    Optional JSON schema to define structured output from the agent
    """

    status: typing.Optional[StatusEnum] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    credits_cost: typing.Optional[str] = pydantic.Field(default=None)
    """
    Credits charged for this task; defaults to configured per‑task cost.
    """

    webhook: typing.Optional[str] = pydantic.Field(default=None)
    """
    HTTP or HTTPS URL invoked when the task finishes.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

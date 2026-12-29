

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .status_enum import StatusEnum


class PatchedTaskDetail(UniversalBaseModel):
    id: typing.Optional[str] = None
    agent: typing.Optional[str] = None
    agent_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.
    """

    organization_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the organization that owns the agent, if any.
    """

    prompt: typing.Optional[str] = None
    output_schema: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    Optional JSON schema to define structured output from the agent
    """

    status: typing.Optional[StatusEnum] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    error_message: typing.Optional[str] = None
    wait: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.
    """

    secrets: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.
    """

    credits_cost: typing.Optional[str] = pydantic.Field(default=None)
    """
    Number of task credits used during execution.
    """

    webhook: typing.Optional[str] = pydantic.Field(default=None)
    """
    HTTP or HTTPS URL invoked when the task finishes.
    """

    webhook_last_called_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp of the last webhook invocation, if any.
    """

    webhook_last_status_code: typing.Optional[int] = pydantic.Field(default=None)
    """
    HTTP status code of the last webhook invocation, if any.
    """

    webhook_last_error: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error message of the last webhook invocation, if any.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_agent_summary import RunAgentSummary
from .run_pending_permission import RunPendingPermission
from .team_status_v1response_api_version import TeamStatusV1ResponseApiVersion


class TeamStatusV1Response(UniversalBaseModel):
    """
    The team's live operational projection.

    Safe operational metadata only - which agents exist, what state they are in,
    which runs are active, and what is awaiting an answer. Never a credential,
    a prompt, or a document body.
    """

    api_version: typing.Optional[TeamStatusV1ResponseApiVersion] = None
    agents: typing.Optional[typing.List[RunAgentSummary]] = None
    active_runs: typing.Optional[typing.List[str]] = None
    pending_permissions: typing.Optional[typing.List[RunPendingPermission]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

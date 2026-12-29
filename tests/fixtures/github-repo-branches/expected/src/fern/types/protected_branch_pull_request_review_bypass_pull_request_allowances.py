

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .integration import Integration
from .simple_user import SimpleUser
from .team import Team


class ProtectedBranchPullRequestReviewBypassPullRequestAllowances(UniversalBaseModel):
    """
    Allow specific users, teams, or apps to bypass pull request requirements.
    """

    users: typing.Optional[typing.List[SimpleUser]] = pydantic.Field(default=None)
    """
    The list of users allowed to bypass pull request requirements.
    """

    teams: typing.Optional[typing.List[Team]] = pydantic.Field(default=None)
    """
    The list of teams allowed to bypass pull request requirements.
    """

    apps: typing.Optional[typing.List[Integration]] = pydantic.Field(default=None)
    """
    The list of apps allowed to bypass pull request requirements.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

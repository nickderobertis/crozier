

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .integration import Integration
from .simple_user import SimpleUser
from .team import Team


class ProtectedBranchPullRequestReviewDismissalRestrictions(UniversalBaseModel):
    users: typing.Optional[typing.List[SimpleUser]] = pydantic.Field(default=None)
    """
    The list of users with review dismissal access.
    """

    teams: typing.Optional[typing.List[Team]] = pydantic.Field(default=None)
    """
    The list of teams with review dismissal access.
    """

    apps: typing.Optional[typing.List[Integration]] = pydantic.Field(default=None)
    """
    The list of apps with review dismissal access.
    """

    url: typing.Optional[str] = None
    users_url: typing.Optional[str] = None
    teams_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

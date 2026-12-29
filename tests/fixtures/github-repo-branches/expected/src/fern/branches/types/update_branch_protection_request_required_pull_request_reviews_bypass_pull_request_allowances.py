

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UpdateBranchProtectionRequestRequiredPullRequestReviewsBypassPullRequestAllowances(UniversalBaseModel):
    """
    Allow specific users, teams, or apps to bypass pull request requirements.
    """

    users: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The list of user `login`s allowed to bypass pull request requirements.
    """

    teams: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The list of team `slug`s allowed to bypass pull request requirements.
    """

    apps: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The list of app `slug`s allowed to bypass pull request requirements.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

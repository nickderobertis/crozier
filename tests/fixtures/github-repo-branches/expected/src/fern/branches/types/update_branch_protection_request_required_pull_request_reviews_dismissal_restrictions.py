

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UpdateBranchProtectionRequestRequiredPullRequestReviewsDismissalRestrictions(UniversalBaseModel):
    """
    Specify which users, teams, and apps can dismiss pull request reviews. Pass an empty `dismissal_restrictions` object to disable. User and team `dismissal_restrictions` are only available for organization-owned repositories. Omit this parameter for personal repositories.
    """

    users: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The list of user `login`s with dismissal access
    """

    teams: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The list of team `slug`s with dismissal access
    """

    apps: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The list of app `slug`s with dismissal access
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

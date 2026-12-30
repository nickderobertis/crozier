

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UpdateBranchProtectionRequestRestrictions(UniversalBaseModel):
    """
    Restrict who can push to the protected branch. User, app, and team `restrictions` are only available for organization-owned repositories. Set to `null` to disable.
    """

    users: typing.List[str] = pydantic.Field()
    """
    The list of user `login`s with push access
    """

    teams: typing.List[str] = pydantic.Field()
    """
    The list of team `slug`s with push access
    """

    apps: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The list of app `slug`s with push access
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

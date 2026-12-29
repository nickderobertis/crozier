

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BranchRestrictionPolicyAppsItemOwner(UniversalBaseModel):
    login: typing.Optional[str] = None
    id: typing.Optional[int] = None
    node_id: typing.Optional[str] = None
    url: typing.Optional[str] = None
    repos_url: typing.Optional[str] = None
    events_url: typing.Optional[str] = None
    hooks_url: typing.Optional[str] = None
    issues_url: typing.Optional[str] = None
    members_url: typing.Optional[str] = None
    public_members_url: typing.Optional[str] = None
    avatar_url: typing.Optional[str] = None
    description: typing.Optional[str] = None
    gravatar_id: typing.Optional[str] = None
    html_url: typing.Optional[str] = None
    followers_url: typing.Optional[str] = None
    following_url: typing.Optional[str] = None
    gists_url: typing.Optional[str] = None
    starred_url: typing.Optional[str] = None
    subscriptions_url: typing.Optional[str] = None
    organizations_url: typing.Optional[str] = None
    received_events_url: typing.Optional[str] = None
    type: typing.Optional[str] = None
    site_admin: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

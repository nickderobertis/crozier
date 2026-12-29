

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BranchRestrictionPolicyTeamsItem(UniversalBaseModel):
    id: typing.Optional[int] = None
    node_id: typing.Optional[str] = None
    url: typing.Optional[str] = None
    html_url: typing.Optional[str] = None
    name: typing.Optional[str] = None
    slug: typing.Optional[str] = None
    description: typing.Optional[str] = None
    privacy: typing.Optional[str] = None
    permission: typing.Optional[str] = None
    members_url: typing.Optional[str] = None
    repositories_url: typing.Optional[str] = None
    parent: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

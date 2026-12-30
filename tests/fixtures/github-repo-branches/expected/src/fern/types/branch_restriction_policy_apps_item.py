

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .branch_restriction_policy_apps_item_owner import BranchRestrictionPolicyAppsItemOwner
from .branch_restriction_policy_apps_item_permissions import BranchRestrictionPolicyAppsItemPermissions


class BranchRestrictionPolicyAppsItem(UniversalBaseModel):
    id: typing.Optional[int] = None
    slug: typing.Optional[str] = None
    node_id: typing.Optional[str] = None
    owner: typing.Optional[BranchRestrictionPolicyAppsItemOwner] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    external_url: typing.Optional[str] = None
    html_url: typing.Optional[str] = None
    created_at: typing.Optional[str] = None
    updated_at: typing.Optional[str] = None
    permissions: typing.Optional[BranchRestrictionPolicyAppsItemPermissions] = None
    events: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

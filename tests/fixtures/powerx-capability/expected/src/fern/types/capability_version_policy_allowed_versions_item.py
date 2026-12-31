

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .capability_version_policy_allowed_versions_item_status import CapabilityVersionPolicyAllowedVersionsItemStatus


class CapabilityVersionPolicyAllowedVersionsItem(UniversalBaseModel):
    version: str
    compatible_with: typing.Optional[typing.List[str]] = None
    status: typing.Optional[CapabilityVersionPolicyAllowedVersionsItemStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

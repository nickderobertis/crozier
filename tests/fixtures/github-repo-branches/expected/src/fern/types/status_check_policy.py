

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .status_check_policy_checks_item import StatusCheckPolicyChecksItem


class StatusCheckPolicy(UniversalBaseModel):
    """
    Status Check Policy
    """

    url: str
    strict: bool
    contexts: typing.List[str]
    checks: typing.List[StatusCheckPolicyChecksItem]
    contexts_url: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .protected_branch_required_status_check_checks_item import ProtectedBranchRequiredStatusCheckChecksItem


class ProtectedBranchRequiredStatusCheck(UniversalBaseModel):
    """
    Protected Branch Required Status Check
    """

    url: typing.Optional[str] = None
    enforcement_level: typing.Optional[str] = None
    contexts: typing.List[str]
    checks: typing.List[ProtectedBranchRequiredStatusCheckChecksItem]
    contexts_url: typing.Optional[str] = None
    strict: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

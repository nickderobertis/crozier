

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleApiServiceconsumermanagementV1PolicyBinding(UniversalBaseModel):
    """
    Translates to IAM Policy bindings (without auditing at this level)
    """

    members: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Uses the same format as in IAM policy. `member` must include both a prefix and ID. For example, `user:{emailId}`, `serviceAccount:{emailId}`, `group:{emailId}`.
    """

    role: typing.Optional[str] = pydantic.Field(default=None)
    """
    Role. (https://cloud.google.com/iam/docs/understanding-roles) For example, `roles/viewer`, `roles/editor`, or `roles/owner`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

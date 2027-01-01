

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .policy_check_result import PolicyCheckResult
from .policy_metadata import PolicyMetadata
from .policy_rule import PolicyRule
from .policy_status import PolicyStatus


class PublishResult(UniversalBaseModel):
    """
    Response object of the publish policy operation
    """

    status: PolicyStatus
    rules: typing.List[PolicyRule]
    check_result: typing_extensions.Annotated[
        PolicyCheckResult, FieldMetadata(alias="checkResult"), pydantic.Field(alias="checkResult")
    ]
    metadata: PolicyMetadata

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

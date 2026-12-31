

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .policy_check_result import PolicyCheckResult


class PolicyValidation(UniversalBaseModel):
    """
    Policy validation object
    """

    status: str = pydantic.Field()
    """
    Validation status
    """

    check_result: typing_extensions.Annotated[
        PolicyCheckResult, FieldMetadata(alias="checkResult"), pydantic.Field(alias="checkResult")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

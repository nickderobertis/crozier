

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .verification_status import VerificationStatus


class Verification(UniversalBaseModel):
    """
    Bit-exact comparison of the target implementation with the software reference on every golden vector.
    """

    backend: str
    cases_checked: int
    compiler: typing.Optional[str] = None
    detail: typing.Optional[str] = None
    mismatch_case: typing.Optional[str] = None
    mismatch_signal: typing.Optional[str] = None
    mismatch_step: typing.Optional[int] = None
    status: VerificationStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

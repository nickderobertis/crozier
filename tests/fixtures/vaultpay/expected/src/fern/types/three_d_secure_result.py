

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .three_d_secure_result_status import ThreeDSecureResultStatus
from .three_d_secure_result_version import ThreeDSecureResultVersion


class ThreeDSecureResult(UniversalBaseModel):
    status: typing.Optional[ThreeDSecureResultStatus] = None
    version: typing.Optional[ThreeDSecureResultVersion] = None
    eci: typing.Optional[str] = pydantic.Field(default=None)
    """
    Electronic Commerce Indicator
    """

    cavv: typing.Optional[str] = pydantic.Field(default=None)
    """
    Cardholder Authentication Verification Value
    """

    ds_transaction_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Directory Server transaction ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

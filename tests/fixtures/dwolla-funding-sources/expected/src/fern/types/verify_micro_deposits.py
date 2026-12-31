

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .verify_micro_deposits_amount1 import VerifyMicroDepositsAmount1
from .verify_micro_deposits_amount2 import VerifyMicroDepositsAmount2


class VerifyMicroDeposits(UniversalBaseModel):
    """
    Request body for verifying micro-deposits
    """

    amount1: VerifyMicroDepositsAmount1
    amount2: VerifyMicroDepositsAmount2

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

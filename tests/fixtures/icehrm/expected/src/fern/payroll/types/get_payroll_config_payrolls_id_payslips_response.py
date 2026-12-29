

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.payslip import Payslip


class GetPayrollConfigPayrollsIdPayslipsResponse(UniversalBaseModel):
    status: typing.Optional[str] = None
    payslips: typing.Optional[typing.List[Payslip]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

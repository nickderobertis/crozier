

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetPayrollConfigPayslipTemplatesDefaultDesignIdResponse(UniversalBaseModel):
    design: typing.Optional[str] = pydantic.Field(default=None)
    """
    JSON-encoded element array for the payslip template.
    """

    columns: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

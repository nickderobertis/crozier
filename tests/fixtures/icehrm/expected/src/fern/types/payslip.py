

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Payslip(UniversalBaseModel):
    """
    A generated payslip document for one employee in a payroll run.
    """

    employee_id: typing.Optional[int] = None
    employee_name: typing.Optional[str] = None
    document_id: typing.Optional[int] = None
    attachment: typing.Optional[str] = pydantic.Field(default=None)
    """
    The backing File name (hash).
    """

    download_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Signed download URL for the payslip file.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

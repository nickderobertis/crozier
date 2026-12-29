

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .company_id import CompanyId
from .compensation import Compensation
from .custom_mappings import CustomMappings
from .id_or_null import IdOrNull
from .payroll_totals import PayrollTotals


class Payroll(UniversalBaseModel):
    check_date: typing.Optional[str] = pydantic.Field(default=None)
    """
    The date on which employees will be paid for the payroll.
    """

    company_id: typing.Optional[CompanyId] = None
    compensations: typing.Optional[typing.List[Compensation]] = pydantic.Field(default=None)
    """
    An array of compensations for the payroll.
    """

    custom_mappings: typing.Optional[CustomMappings] = None
    end_date: typing.Optional[str] = pydantic.Field(default=None)
    """
    The end date, inclusive, of the pay period.
    """

    id: typing.Optional[IdOrNull] = None
    processed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not the payroll has been successfully processed. Note that processed payrolls cannot be updated.
    """

    processed_date: typing.Optional[str] = pydantic.Field(default=None)
    """
    The date the payroll was processed.
    """

    start_date: typing.Optional[str] = pydantic.Field(default=None)
    """
    The start date, inclusive, of the pay period.
    """

    totals: typing.Optional[PayrollTotals] = pydantic.Field(default=None)
    """
    The overview of the payroll totals.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

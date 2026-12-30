

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .plan_status import PlanStatus
from .plan_unit_of_measurement import PlanUnitOfMeasurement
from .product_usage import ProductUsage


class Plan(UniversalBaseModel):
    account_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The account ID of the account that this Plan & Usage information is associated with
    """

    plan_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the plan for the current account
    """

    product_usages: typing.Optional[typing.List[ProductUsage]] = pydantic.Field(default=None)
    """
    Array of products under this account
    """

    status: typing.Optional[PlanStatus] = pydantic.Field(default=None)
    """
    The status of the plan for the current account
    """

    unit_of_measurement: typing.Optional[PlanUnitOfMeasurement] = pydantic.Field(default=None)
    """
    The unit by which we measure the `usage` of this account
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

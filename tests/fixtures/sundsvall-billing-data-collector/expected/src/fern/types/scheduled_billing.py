

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .scheduled_billing_invoiced_in import ScheduledBillingInvoicedIn
from .scheduled_billing_source import ScheduledBillingSource


class ScheduledBilling(UniversalBaseModel):
    """
    Scheduled billing
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique id for scheduled billing
    """

    external_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="externalId"),
        pydantic.Field(alias="externalId", description="External id in source system"),
    ]
    """
    External id in source system
    """

    source: ScheduledBillingSource = pydantic.Field()
    """
    Source system where billing data is collected
    """

    billing_days_of_month: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="billingDaysOfMonth"), pydantic.Field(alias="billingDaysOfMonth")
    ]
    billing_months: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="billingMonths"), pydantic.Field(alias="billingMonths")
    ]
    last_billed: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastBilled"),
        pydantic.Field(alias="lastBilled", description="Timestamp when of last successful billing"),
    ] = None
    """
    Timestamp when of last successful billing
    """

    next_scheduled_billing: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="nextScheduledBilling"),
        pydantic.Field(alias="nextScheduledBilling", description="Date of next scheduled billing if still active"),
    ] = None
    """
    Date of next scheduled billing if still active
    """

    paused: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If set to true, scheduled billing will not be triggered
    """

    invoiced_in: typing_extensions.Annotated[
        typing.Optional[ScheduledBillingInvoicedIn],
        FieldMetadata(alias="invoicedIn"),
        pydantic.Field(
            alias="invoicedIn",
            description="Direction of invoicing on the contract — used to detect ADVANCE↔ARREARS switches mid-contract.",
        ),
    ] = None
    """
    Direction of invoicing on the contract — used to detect ADVANCE↔ARREARS switches mid-contract.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

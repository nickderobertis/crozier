

import typing

from .billing_status_enum import BillingStatusEnum
from .blank_enum import BlankEnum
from .null_enum import NullEnum

SubscriptionBillingStatus = typing.Union[BillingStatusEnum, BlankEnum, typing.Optional[NullEnum]]

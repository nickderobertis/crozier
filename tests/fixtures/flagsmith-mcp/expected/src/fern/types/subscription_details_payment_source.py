

import typing

from .null_enum import NullEnum
from .payment_source_enum import PaymentSourceEnum

SubscriptionDetailsPaymentSource = typing.Union[PaymentSourceEnum, typing.Optional[NullEnum]]

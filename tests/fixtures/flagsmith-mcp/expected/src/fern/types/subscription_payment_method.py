

import typing

from .blank_enum import BlankEnum
from .null_enum import NullEnum
from .payment_method_enum import PaymentMethodEnum

SubscriptionPaymentMethod = typing.Union[PaymentMethodEnum, BlankEnum, typing.Optional[NullEnum]]

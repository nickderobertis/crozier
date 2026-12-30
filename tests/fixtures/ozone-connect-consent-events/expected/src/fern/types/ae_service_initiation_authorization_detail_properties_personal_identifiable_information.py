

import typing

from .ae_payment_pii import AePaymentPii
from .aejwe_payment_pii import AejwePaymentPii

AeServiceInitiationAuthorizationDetailPropertiesPersonalIdentifiableInformation = typing.Union[
    AejwePaymentPii, AePaymentPii
]

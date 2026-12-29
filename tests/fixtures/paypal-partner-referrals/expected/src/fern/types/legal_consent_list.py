

import typing

from .legal_consent import LegalConsent

LegalConsentList = typing.List[LegalConsent]
"""
An array of all consents that the partner has received from this seller. If `SHARE_DATA_CONSENT` is not granted, PayPal does not store customer data.
"""

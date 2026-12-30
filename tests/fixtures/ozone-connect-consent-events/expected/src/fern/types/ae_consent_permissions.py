

import typing

from .ae_consent_permissions_item import AeConsentPermissionsItem

AeConsentPermissions = typing.List[AeConsentPermissionsItem]
"""
Specifies the permitted Account Access data types.
This is a list of the data groups being consented by the User, and requested for authorization with the LFI.

This allows a TPP to request a balance check permission.
"""

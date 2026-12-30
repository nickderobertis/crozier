

import typing

from ...types.deferred_credential_response import DeferredCredentialResponse
from ...types.immediate_credential_response import ImmediateCredentialResponse

Oid4VciIssuerControllerCredentialEndpointResponse = typing.Union[
    ImmediateCredentialResponse, DeferredCredentialResponse
]



import typing

from .verifiable_credential import VerifiableCredential

VerifiablePresentationVerifiableCredential = typing.Union[VerifiableCredential, typing.List[VerifiableCredential]]

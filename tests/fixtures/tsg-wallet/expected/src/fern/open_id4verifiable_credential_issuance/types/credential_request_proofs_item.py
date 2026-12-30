

import typing

from ...types.attestation_proof import AttestationProof
from ...types.di_vp_proof import DiVpProof
from ...types.jwt_proof import JwtProof

CredentialRequestProofsItem = typing.Union[JwtProof, DiVpProof, AttestationProof]

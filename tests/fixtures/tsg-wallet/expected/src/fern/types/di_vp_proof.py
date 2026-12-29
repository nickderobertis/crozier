

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .di_vp_proof_proof_type import DiVpProofProofType
from .vp_proof import VpProof


class DiVpProof(UniversalBaseModel):
    proof_type: DiVpProofProofType
    di_vp: VpProof

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

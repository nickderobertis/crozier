

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .evidence_entry import EvidenceEntry
from .evidence_page_result_contract_version import EvidencePageResultContractVersion
from .evidence_verdict import EvidenceVerdict


class EvidencePageResult(UniversalBaseModel):
    """
    A bounded raw range and its verification.
    """

    contract_version: EvidencePageResultContractVersion
    entries: typing.List[EvidenceEntry]
    from_sequence: int
    next_from: typing.Optional[int] = None
    scope: str
    to_sequence: typing.Optional[int] = None
    verification: EvidenceVerdict

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

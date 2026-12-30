

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .evidence_entry import EvidenceEntry
from .evidence_export_result_contract_version import EvidenceExportResultContractVersion
from .evidence_export_result_policy_versions_value import EvidenceExportResultPolicyVersionsValue
from .evidence_verdict import EvidenceVerdict


class EvidenceExportResult(UniversalBaseModel):
    """
    A deterministic bounded raw evidence bundle.
    """

    contract_version: EvidenceExportResultContractVersion
    entries: typing.List[EvidenceEntry]
    entry_count: int
    from_sequence: int
    manifest_hash: str
    manifest_version: typing.Optional[str] = pydantic.Field(default=None)
    """
    Which manifest recipe the digest was taken under. A bundle without it predates v3 and is tried against v1 and v2.
    """

    next_from: typing.Optional[int] = None
    policy_versions: typing.Optional[typing.Dict[str, EvidenceExportResultPolicyVersionsValue]] = pydantic.Field(
        default=None
    )
    """
    One key for every distinct policy version an included effect names, with the bytes or the reason there are none. A missing key is a verification failure, never a successful empty map.
    """

    recovery_context: typing.Optional[typing.List[EvidenceEntry]] = pydantic.Field(default=None)
    """
    Exact entries after the included range, contiguous from its last hash, carried so a verifier can see the closure of the epochs the range represents; supporting context, never additional decision coverage.
    """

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

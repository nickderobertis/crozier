

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .agent_failure import AgentFailure
from .editor_report import EditorReport
from .fact_check_report import FactCheckReport
from .gatekeeper_verdict import GatekeeperVerdict
from .slop_report import SlopReport


class ReviewBundle(UniversalBaseModel):
    """
    The aggregate review result for one CV — each of the four advisory reports, optional. A null
    report means that agent didn't apply (N/A for this CV, e.g. a keyless / no-job draft has no
    posting so `gatekeeper`/`editor` stay null); an agent that ran and degraded is listed in
    `failures` instead. Nothing here gates export; only the sign-off gate does.

    `cvVersion` is the EXACT version of the CV the server reviewed (the row it loaded), so the
    client can tell whether the review still matches the CV on screen: a save since the review
    (or a concurrent edit in another tab) bumps the version, and the mismatch marks the review
    version-drifted — a presentation signal only (ADR 0016): its surfaces stay visible,
    stale-marked, never hidden.
    """

    cv_version: typing_extensions.Annotated[int, FieldMetadata(alias="cvVersion"), pydantic.Field(alias="cvVersion")]
    editor: typing.Optional[EditorReport] = None
    fact_check: typing_extensions.Annotated[
        typing.Optional[FactCheckReport], FieldMetadata(alias="factCheck"), pydantic.Field(alias="factCheck")
    ] = None
    failures: typing.Optional[typing.List[AgentFailure]] = None
    gatekeeper: typing.Optional[GatekeeperVerdict] = None
    resolved_anchor_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="resolvedAnchorIds"),
        pydantic.Field(alias="resolvedAnchorIds"),
    ] = None
    slop: typing.Optional[SlopReport] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dupe_reason import DupeReason
from .dupe_relation import DupeRelation
from .hdr_evidence_status import HdrEvidenceStatus
from .hdr_facts import HdrFacts


class DupeMatchProjection(UniversalBaseModel):
    category: typing.Optional[str] = None
    codec: typing.Optional[str] = None
    container: typing.Optional[str] = None
    date: typing.Optional[str] = None
    edition: typing.Optional[str] = None
    episode: typing.Optional[int] = None
    evidence_status: typing_extensions.Annotated[
        typing.Optional[HdrEvidenceStatus],
        FieldMetadata(alias="evidenceStatus"),
        pydantic.Field(alias="evidenceStatus"),
    ] = None
    flags: typing.Optional[typing.List[str]] = None
    group: typing.Optional[str] = None
    hdr: HdrFacts
    id: typing.Optional[str] = None
    internal: bool
    link: typing.Optional[str] = None
    name: str
    pack: bool
    provider: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    reasons: typing.Optional[typing.List[DupeReason]] = None
    region: typing.Optional[str] = None
    relation: typing.Optional[DupeRelation] = None
    release_origin: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="releaseOrigin"), pydantic.Field(alias="releaseOrigin")
    ] = None
    repack: typing.Optional[str] = None
    resolution: typing.Optional[str] = None
    season: typing.Optional[int] = None
    size_bytes: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="sizeBytes"), pydantic.Field(alias="sizeBytes")
    ] = None
    source: typing.Optional[str] = None
    three_d: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="threeD"), pydantic.Field(alias="threeD")
    ] = None
    trumpable: bool
    type: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

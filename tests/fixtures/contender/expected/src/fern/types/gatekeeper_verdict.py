

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .decision import Decision
from .thread import Thread


class GatekeeperVerdict(UniversalBaseModel):
    """
    Gatekeeper (OpenAI) — simulates the recruiter / ATS first-pass screen for THIS posting.
    """

    ats_match_score: typing_extensions.Annotated[
        int, FieldMetadata(alias="atsMatchScore"), pydantic.Field(alias="atsMatchScore")
    ]
    decision: Decision
    missing_keywords: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="missingKeywords"),
        pydantic.Field(alias="missingKeywords"),
    ] = None
    recruiter_notes: typing_extensions.Annotated[
        str, FieldMetadata(alias="recruiterNotes"), pydantic.Field(alias="recruiterNotes")
    ]
    threads: typing.Optional[typing.List[Thread]] = None
    unmet_must_haves: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="unmetMustHaves"), pydantic.Field(alias="unmetMustHaves")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

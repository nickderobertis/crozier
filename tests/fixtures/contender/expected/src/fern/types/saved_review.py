

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .review_bundle import ReviewBundle
from .thread_decision import ThreadDecision


class SavedReview(UniversalBaseModel):
    """
    The persisted latest review run for one CV (ADR 0013) — what `GET .../cv/{id}/review` returns
    when a run is stored (200-null when none is). `bundle` is the exact `ReviewBundle` that was
    reviewed; `reviewedText` maps `bulletId -> text` at review time (server-derived); `decisions`
    maps an opaque client `threadKey -> accepted|rejected` (last-write-wins, invariant 7).
    `updatedAt` is the stored-row time.
    """

    bundle: ReviewBundle
    cv_id: typing_extensions.Annotated[str, FieldMetadata(alias="cvId"), pydantic.Field(alias="cvId")]
    decisions: typing.Dict[str, ThreadDecision]
    reviewed_text: typing_extensions.Annotated[
        typing.Dict[str, str], FieldMetadata(alias="reviewedText"), pydantic.Field(alias="reviewedText")
    ]
    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

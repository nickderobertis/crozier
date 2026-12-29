

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_inference_review_named_grant import RunInferenceReviewNamedGrant
from .run_inference_review_named_presence import RunInferenceReviewNamedPresence
from .run_inference_review_named_preset import RunInferenceReviewNamedPreset
from .run_inference_review_named_schema_version import RunInferenceReviewNamedSchemaVersion


class RunInferenceReviewNamed(UniversalBaseModel):
    schema_version: RunInferenceReviewNamedSchemaVersion
    revision: int
    review_id: str
    expires_at: dt.datetime
    ref: str
    source_env: str
    label: str
    presence: RunInferenceReviewNamedPresence
    preset: typing.Optional[RunInferenceReviewNamedPreset] = pydantic.Field(default=None)
    """
    Native agent preset selected from the preset catalog
    """

    grant: RunInferenceReviewNamedGrant
    run_id: str
    approval_required: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

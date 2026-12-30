

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_inference_review_none_schema_version import RunInferenceReviewNoneSchemaVersion


class RunInferenceReviewNone(UniversalBaseModel):
    schema_version: RunInferenceReviewNoneSchemaVersion
    run_id: str
    approval_required: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

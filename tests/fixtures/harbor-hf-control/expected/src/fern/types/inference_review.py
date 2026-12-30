

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .inference_review_grant import InferenceReviewGrant
from .inference_review_presence import InferenceReviewPresence
from .inference_review_preset import InferenceReviewPreset
from .inference_review_schema_version import InferenceReviewSchemaVersion
from .workbench_recipe import WorkbenchRecipe


class InferenceReview(UniversalBaseModel):
    schema_version: InferenceReviewSchemaVersion
    revision: int
    review_id: str
    expires_at: dt.datetime
    ref: str
    source_env: str
    label: str
    presence: InferenceReviewPresence
    recipe: typing.Optional[WorkbenchRecipe] = None
    preset: typing.Optional[InferenceReviewPreset] = pydantic.Field(default=None)
    """
    Native agent preset selected from the preset catalog
    """

    grant: InferenceReviewGrant

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .review_context import ReviewContext


class FigureBinding(UniversalBaseModel):
    files: typing.Dict[str, str]
    result_id: str
    result_sha256: str
    review: ReviewContext
    run_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SpotSubmissionMetadata(UniversalBaseModel):
    """
    Verdict for a single ``submit_differences`` call attached by ``call_id``.
    """

    round_number: int
    team_id: str
    submitted_items: typing.List[str]
    matched_difference_indices: typing.List[int]
    false_positive_count: int
    found_all: bool
    characters_at_submission: int
    explanation: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

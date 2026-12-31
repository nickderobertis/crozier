

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ats_answer import AtsAnswer
from .ats_application_cv import AtsApplicationCv


class AtsApplication(UniversalBaseModel):
    id: typing.Optional[int] = None
    ats_candidate_id: typing.Optional[int] = None
    ats_job_posting_id: typing.Optional[int] = None
    ats_application_phase_id: typing.Optional[int] = None
    ats_application_phase_name: typing.Optional[str] = None
    ats_application_phase_type: typing.Optional[str] = None
    ats_job_posting_title: typing.Optional[str] = None
    conversation_id: typing.Optional[int] = None
    cover_letter: typing.Optional[str] = None
    cv: typing.Optional[AtsApplicationCv] = None
    photo: typing.Optional[str] = None
    disqualified_reason: typing.Optional[str] = None
    email: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    full_name: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    medium: typing.Optional[str] = None
    personal_url: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    qualified: typing.Optional[bool] = None
    rating_average: typing.Optional[int] = None
    source: typing.Optional[str] = None
    talent_pool: typing.Optional[bool] = None
    created_at: typing.Optional[str] = None
    answers: typing.Optional[typing.List[AtsAnswer]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ats_question import AtsQuestion


class AtsJobPosting(UniversalBaseModel):
    id: typing.Optional[int] = None
    creation_date: typing.Optional[str] = None
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    remote: typing.Optional[bool] = None
    status: typing.Optional[str] = None
    schedule_type: typing.Optional[str] = None
    team_id: typing.Optional[int] = None
    location_id: typing.Optional[int] = None
    legal_entity_id: typing.Optional[int] = None
    ats_company_id: typing.Optional[int] = None
    salary_format: typing.Optional[str] = None
    salary_from_amount_in_cents: typing.Optional[int] = None
    salary_to_amount_in_cents: typing.Optional[int] = None
    cv_requirement: typing.Optional[str] = None
    cover_letter_requirement: typing.Optional[str] = None
    phone_requirement: typing.Optional[str] = None
    photo_requirement: typing.Optional[str] = None
    questions: typing.Optional[typing.List[AtsQuestion]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

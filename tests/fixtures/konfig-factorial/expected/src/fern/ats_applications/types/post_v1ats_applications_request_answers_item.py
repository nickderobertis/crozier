

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .post_v1ats_applications_request_answers_item_value import PostV1AtsApplicationsRequestAnswersItemValue


class PostV1AtsApplicationsRequestAnswersItem(UniversalBaseModel):
    ats_question_id: float
    value: PostV1AtsApplicationsRequestAnswersItemValue

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

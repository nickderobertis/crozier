

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PostFormsSlugAnswerResponse(UniversalBaseModel):
    type: typing.Optional[str] = None
    message: typing.Optional[str] = None
    submission_id: typing.Optional[str] = None
    is_first_submission: typing.Optional[bool] = None
    redirect: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

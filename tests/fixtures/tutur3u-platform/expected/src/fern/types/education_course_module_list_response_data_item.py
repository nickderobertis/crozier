

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EducationCourseModuleListResponseDataItem(UniversalBaseModel):
    id: str
    group_id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    is_public: typing.Optional[bool] = None
    is_published: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

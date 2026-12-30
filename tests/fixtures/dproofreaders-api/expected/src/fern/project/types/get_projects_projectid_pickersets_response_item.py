

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_projects_projectid_pickersets_response_item_subsets_item import (
    GetProjectsProjectidPickersetsResponseItemSubsetsItem,
)


class GetProjectsProjectidPickersetsResponseItem(UniversalBaseModel):
    name: typing.Optional[str] = None
    subsets: typing.Optional[typing.List[GetProjectsProjectidPickersetsResponseItemSubsetsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

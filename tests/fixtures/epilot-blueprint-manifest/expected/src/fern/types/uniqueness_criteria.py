

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .uniqueness_criteria_resource_type import UniquenessCriteriaResourceType


class UniquenessCriteria(UniversalBaseModel):
    org_id: str
    resource_type: UniquenessCriteriaResourceType
    fields: typing.List[str]
    propagated_to: typing.Optional[typing.List[str]] = None
    updated_at: dt.datetime
    updated_by: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

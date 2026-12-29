

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .lab_summary import LabSummary


class LabListResponse(UniversalBaseModel):
    total: typing.Optional[int] = None
    page: typing.Optional[int] = None
    limit: typing.Optional[int] = None
    labs: typing.Optional[typing.List[LabSummary]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

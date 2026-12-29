

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .conflict_error_body_data import ConflictErrorBodyData
from .conflict_error_body_name import ConflictErrorBodyName


class ConflictErrorBody(UniversalBaseModel):
    name: ConflictErrorBodyName
    data: ConflictErrorBodyData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

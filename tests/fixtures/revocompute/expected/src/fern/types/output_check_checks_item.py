

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .output_check_checks_item_status import OutputCheckChecksItemStatus


class OutputCheckChecksItem(UniversalBaseModel):
    view_id: typing.Optional[str] = None
    source: typing.Optional[str] = None
    file_id: typing.Optional[str] = None
    required: bool
    status: OutputCheckChecksItemStatus
    matched: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

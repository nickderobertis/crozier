

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .import_result_entry import ImportResultEntry


class ImportStatusResponse(UniversalBaseModel):
    status: str
    stage: str
    total: int
    processed: int
    progress: float
    results: typing.Optional[typing.List[ImportResultEntry]] = None
    error: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

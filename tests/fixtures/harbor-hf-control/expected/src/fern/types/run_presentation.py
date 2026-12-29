

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_presentation_schema_version import RunPresentationSchemaVersion


class RunPresentation(UniversalBaseModel):
    schema_version: RunPresentationSchemaVersion
    run_id: str
    revision: int
    updated_at: dt.datetime
    actor: str
    archived: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

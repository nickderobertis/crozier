

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .blueprint_id import BlueprintId
from .blueprint_job_id import BlueprintJobId


class BlueprintJobEventData(UniversalBaseModel):
    installed_blueprint_id: typing.Optional[BlueprintId] = None
    export_job_id: typing.Optional[BlueprintJobId] = None
    resources: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

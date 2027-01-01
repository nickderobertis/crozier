

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.blueprint_id import BlueprintId
from ...types.blueprint_job_id import BlueprintJobId


class RetryInstallationJobResponse(UniversalBaseModel):
    job_id: typing.Optional[BlueprintJobId] = None
    destination_blueprint_id: typing.Optional[BlueprintId] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

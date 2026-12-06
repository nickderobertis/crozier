

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetTriggerV1Response(UniversalBaseModel):
    id: str
    name: str
    owner: str
    created_by: str
    created_at: dt.datetime
    cron_schedule: str
    docker_image_batch_job_bundle_id: str
    default_job_config: typing.Optional[typing.Dict[str, typing.Any]] = None
    default_job_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

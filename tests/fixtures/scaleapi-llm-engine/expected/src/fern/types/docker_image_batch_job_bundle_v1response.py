

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DockerImageBatchJobBundleV1Response(UniversalBaseModel):
    id: str
    name: str
    created_at: dt.datetime
    image_repository: str
    image_tag: str
    command: typing.List[str]
    env: typing.Dict[str, str]
    mount_location: typing.Optional[str] = None
    cpus: typing.Optional[str] = None
    memory: typing.Optional[str] = None
    storage: typing.Optional[str] = None
    gpus: typing.Optional[int] = None
    gpu_type: typing.Optional[str] = None
    public: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

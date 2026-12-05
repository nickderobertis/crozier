

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .docker_image_batch_job_bundle_v1response import DockerImageBatchJobBundleV1Response


class ListDockerImageBatchJobBundleV1Response(UniversalBaseModel):
    docker_image_batch_job_bundles: typing.List[DockerImageBatchJobBundleV1Response]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

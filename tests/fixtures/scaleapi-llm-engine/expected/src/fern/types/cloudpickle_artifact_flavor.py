

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cloudpickle_artifact_flavor_framework import CloudpickleArtifactFlavorFramework


class CloudpickleArtifactFlavor(UniversalBaseModel):
    """
    This is the entity-layer class for the Model Bundle flavor of a cloudpickle artifact.
    """

    requirements: typing.List[str]
    framework: CloudpickleArtifactFlavorFramework
    app_config: typing.Optional[typing.Dict[str, typing.Any]] = None
    location: str
    load_predict_fn: str
    load_model_fn: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

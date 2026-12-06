

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .zip_artifact_flavor_framework import ZipArtifactFlavorFramework


class ZipArtifactFlavor(UniversalBaseModel):
    """
    This is the entity-layer class for the Model Bundle flavor of a zip artifact.
    """

    requirements: typing.List[str]
    framework: ZipArtifactFlavorFramework
    app_config: typing.Optional[typing.Dict[str, typing.Any]] = None
    location: str
    load_predict_fn_module_path: str
    load_model_fn_module_path: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

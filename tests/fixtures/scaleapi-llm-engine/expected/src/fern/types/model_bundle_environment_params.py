

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .model_bundle_framework_type import ModelBundleFrameworkType


class ModelBundleEnvironmentParams(UniversalBaseModel):
    """
    This is the entity-layer class for the Model Bundle environment parameters. Being an
    entity-layer class, it should be a plain data object.
    """

    framework_type: ModelBundleFrameworkType
    pytorch_image_tag: typing.Optional[str] = None
    tensorflow_version: typing.Optional[str] = None
    ecr_repo: typing.Optional[str] = None
    image_tag: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

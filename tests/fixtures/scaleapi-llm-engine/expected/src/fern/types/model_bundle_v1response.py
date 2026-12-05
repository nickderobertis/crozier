

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .model_bundle_environment_params import ModelBundleEnvironmentParams
from .model_bundle_packaging_type import ModelBundlePackagingType


class ModelBundleV1Response(UniversalBaseModel):
    """
    Response object for a single Model Bundle.
    """

    id: str
    name: str
    location: str
    requirements: typing.List[str]
    env_params: ModelBundleEnvironmentParams
    packaging_type: ModelBundlePackagingType
    metadata: typing.Dict[str, typing.Any]
    app_config: typing.Optional[typing.Dict[str, typing.Any]] = None
    created_at: dt.datetime
    model_artifact_ids: typing.List[str]
    schema_location: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

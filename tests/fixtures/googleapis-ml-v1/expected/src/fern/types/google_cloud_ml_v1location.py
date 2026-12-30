

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_cloud_ml_v1capability import GoogleCloudMlV1Capability


class GoogleCloudMlV1Location(UniversalBaseModel):
    capabilities: typing.Optional[typing.List[GoogleCloudMlV1Capability]] = pydantic.Field(default=None)
    """
    Capabilities available in the location.
    """

    name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

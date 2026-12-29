

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .google_cloud_ml_v1study import GoogleCloudMlV1Study


class GoogleCloudMlV1ListStudiesResponse(UniversalBaseModel):
    studies: typing.Optional[typing.List[GoogleCloudMlV1Study]] = pydantic.Field(default=None)
    """
    The studies associated with the project.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(GoogleCloudMlV1ListStudiesResponse)



from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class CloudError(UniversalBaseModel):
    """
    An error response from the service.
    """

    error: typing.Optional["CloudErrorBody"] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .cloud_error_body import CloudErrorBody

update_forward_refs(CloudError, CloudErrorBody=CloudErrorBody)



from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class GoogleCloudContentwarehouseV1PropertyArray(UniversalBaseModel):
    """
    Property values.
    """

    properties: typing.Optional[typing.List["GoogleCloudContentwarehouseV1Property"]] = pydantic.Field(default=None)
    """
    List of property values.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .google_cloud_contentwarehouse_v1property import GoogleCloudContentwarehouseV1Property

update_forward_refs(
    GoogleCloudContentwarehouseV1PropertyArray,
    GoogleCloudContentwarehouseV1Property=GoogleCloudContentwarehouseV1Property,
)

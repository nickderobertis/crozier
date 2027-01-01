

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .common_manifest_fields import CommonManifestFields
from .manifest_timestamp_fields import ManifestTimestampFields


class ManifestItem(CommonManifestFields, ManifestTimestampFields):
    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .licensed_resource_source_features_dict import LicensedResourceSourceFeaturesDict
from .licensed_resource_source_protection import LicensedResourceSourceProtection


class LicensedResourceSource(UniversalBaseModel):
    id: int
    description: str
    thumbnail: str
    features: LicensedResourceSourceFeaturesDict
    doi: typing.Optional[str] = None
    license_key: str
    license_version: str
    protection: LicensedResourceSourceProtection
    available_from_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

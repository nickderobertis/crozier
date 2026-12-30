

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .account_feature_source import AccountFeatureSource


class AccountFeature(UniversalBaseModel):
    feature_id: typing.Optional[str] = None
    sources: typing.Optional[typing.List[AccountFeatureSource]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .licensed_resource import LicensedResource
from .licensed_resource_type import LicensedResourceType


class LicensedItemGet(UniversalBaseModel):
    licensed_item_id: str
    key: str
    version: str
    display_name: str
    licensed_resource_type: LicensedResourceType
    licensed_resources: typing.List[LicensedResource]
    pricing_plan_id: int
    is_hidden_on_market: bool
    created_at: dt.datetime
    modified_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

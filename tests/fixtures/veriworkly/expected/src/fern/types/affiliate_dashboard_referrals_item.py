

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .affiliate_dashboard_referrals_item_status import AffiliateDashboardReferralsItemStatus


class AffiliateDashboardReferralsItem(UniversalBaseModel):
    id: typing.Optional[str] = None
    status: typing.Optional[AffiliateDashboardReferralsItemStatus] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    converted_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="convertedAt"), pydantic.Field(alias="convertedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

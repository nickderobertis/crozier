

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .additional_subscription_info import AdditionalSubscriptionInfo
from .pagination import Pagination


class AdditionalSubscriptionInfoList(UniversalBaseModel):
    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of additional information sets of subscription returned.
    """

    list_: typing_extensions.Annotated[
        typing.Optional[typing.List[AdditionalSubscriptionInfo]],
        FieldMetadata(alias="list"),
        pydantic.Field(alias="list"),
    ] = None
    pagination: typing.Optional[Pagination] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

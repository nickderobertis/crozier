

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .four_hundred_twenty_two_details_item_product_ppcp_unauthorized_description import (
    FourHundredTwentyTwoDetailsItemProductPpcpUnauthorizedDescription,
)
from .four_hundred_twenty_two_details_item_user_not_found_description import (
    FourHundredTwentyTwoDetailsItemUserNotFoundDescription,
)


class FourHundredTwentyTwoDetailsItem_UserNotFound(UniversalBaseModel):
    issue: typing.Literal["USER_NOT_FOUND"] = "USER_NOT_FOUND"
    description: typing.Optional[FourHundredTwentyTwoDetailsItemUserNotFoundDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class FourHundredTwentyTwoDetailsItem_AccountStatusError(UniversalBaseModel):
    issue: typing.Literal["ACCOUNT_STATUS_ERROR"] = "ACCOUNT_STATUS_ERROR"
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class FourHundredTwentyTwoDetailsItem_ProductPpcpUnauthorized(UniversalBaseModel):
    issue: typing.Literal["PRODUCT_PPCP_UNAUTHORIZED"] = "PRODUCT_PPCP_UNAUTHORIZED"
    description: typing.Optional[FourHundredTwentyTwoDetailsItemProductPpcpUnauthorizedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


FourHundredTwentyTwoDetailsItem = typing_extensions.Annotated[
    typing.Union[
        FourHundredTwentyTwoDetailsItem_UserNotFound,
        FourHundredTwentyTwoDetailsItem_AccountStatusError,
        FourHundredTwentyTwoDetailsItem_ProductPpcpUnauthorized,
    ],
    pydantic.Field(discriminator="issue"),
]

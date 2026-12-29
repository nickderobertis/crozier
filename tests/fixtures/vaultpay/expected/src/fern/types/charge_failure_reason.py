

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ach_failure_return_code import AchFailureReturnCode
from .card_failure_decline_code import CardFailureDeclineCode


class ChargeFailureReason_Card(UniversalBaseModel):
    """
    Present only when `status` is `failed`. Structure depends on payment rail.
    """

    type: typing.Literal["card"] = "card"
    decline_code: typing.Optional[CardFailureDeclineCode] = None
    message: typing.Optional[str] = None
    network_code: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ChargeFailureReason_Ach(UniversalBaseModel):
    """
    Present only when `status` is `failed`. Structure depends on payment rail.
    """

    type: typing.Literal["ach"] = "ach"
    return_code: typing.Optional[AchFailureReturnCode] = None
    return_description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ChargeFailureReason_Network(UniversalBaseModel):
    """
    Present only when `status` is `failed`. Structure depends on payment rail.
    """

    type: typing.Literal["network"] = "network"
    code: typing.Optional[str] = None
    message: typing.Optional[str] = None
    retryable: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ChargeFailureReason = typing_extensions.Annotated[
    typing.Union[ChargeFailureReason_Card, ChargeFailureReason_Ach, ChargeFailureReason_Network],
    pydantic.Field(discriminator="type"),
]

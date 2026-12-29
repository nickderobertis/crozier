

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_active_or_historic_currency_and_amount0 import AeActiveOrHistoricCurrencyAndAmount0
from .ae_product_rewards_benefits_cashback_properties_frequency_paid import (
    AeProductRewardsBenefitsCashbackPropertiesFrequencyPaid,
)


class AeProductBenefitRewardsTypes_Cashback(UniversalBaseModel):
    type: typing_extensions.Annotated[
        typing.Literal["Cashback"], FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ] = "Cashback"
    balance: typing_extensions.Annotated[
        typing.Optional[AeActiveOrHistoricCurrencyAndAmount0],
        FieldMetadata(alias="Balance"),
        pydantic.Field(alias="Balance"),
    ] = None
    reward_basis: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="RewardBasis"), pydantic.Field(alias="RewardBasis")
    ] = None
    frequency_paid: typing_extensions.Annotated[
        typing.Optional[AeProductRewardsBenefitsCashbackPropertiesFrequencyPaid],
        FieldMetadata(alias="FrequencyPaid"),
        pydantic.Field(alias="FrequencyPaid"),
    ] = None
    name: typing_extensions.Annotated[str, FieldMetadata(alias="Name"), pydantic.Field(alias="Name")]
    description: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Description"), pydantic.Field(alias="Description")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AeProductBenefitRewardsTypes_Points(UniversalBaseModel):
    type: typing_extensions.Annotated[
        typing.Literal["Points"], FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ] = "Points"
    points_type: typing_extensions.Annotated[str, FieldMetadata(alias="PointsType"), pydantic.Field(alias="PointsType")]
    balance: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Balance"), pydantic.Field(alias="Balance")
    ] = None
    expiry_date: typing_extensions.Annotated[
        typing.Optional[dt.date], FieldMetadata(alias="ExpiryDate"), pydantic.Field(alias="ExpiryDate")
    ] = None
    reward_basis: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="RewardBasis"), pydantic.Field(alias="RewardBasis")
    ] = None
    name: typing_extensions.Annotated[str, FieldMetadata(alias="Name"), pydantic.Field(alias="Name")]
    description: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Description"), pydantic.Field(alias="Description")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AeProductBenefitRewardsTypes_ComplimentaryServices(UniversalBaseModel):
    type: typing_extensions.Annotated[
        typing.Literal["ComplimentaryServices"], FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ] = "ComplimentaryServices"
    reward_basis: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="RewardBasis"), pydantic.Field(alias="RewardBasis")
    ]
    name: typing_extensions.Annotated[str, FieldMetadata(alias="Name"), pydantic.Field(alias="Name")]
    description: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Description"), pydantic.Field(alias="Description")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AeProductBenefitRewardsTypes_Discounts(UniversalBaseModel):
    type: typing_extensions.Annotated[
        typing.Literal["Discounts"], FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ] = "Discounts"
    reward_basis: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="RewardBasis"), pydantic.Field(alias="RewardBasis")
    ]
    name: typing_extensions.Annotated[str, FieldMetadata(alias="Name"), pydantic.Field(alias="Name")]
    description: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Description"), pydantic.Field(alias="Description")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AeProductBenefitRewardsTypes_Lifestyle(UniversalBaseModel):
    type: typing_extensions.Annotated[
        typing.Literal["Lifestyle"], FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ] = "Lifestyle"
    reward_basis: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="RewardBasis"), pydantic.Field(alias="RewardBasis")
    ]
    name: typing_extensions.Annotated[str, FieldMetadata(alias="Name"), pydantic.Field(alias="Name")]
    description: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Description"), pydantic.Field(alias="Description")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AeProductBenefitRewardsTypes_Protection(UniversalBaseModel):
    type: typing_extensions.Annotated[
        typing.Literal["Protection"], FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ] = "Protection"
    reward_basis: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="RewardBasis"), pydantic.Field(alias="RewardBasis")
    ]
    name: typing_extensions.Annotated[str, FieldMetadata(alias="Name"), pydantic.Field(alias="Name")]
    description: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Description"), pydantic.Field(alias="Description")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AeProductBenefitRewardsTypes_Other(UniversalBaseModel):
    type: typing_extensions.Annotated[
        typing.Literal["Other"], FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ] = "Other"
    reward_basis: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="RewardBasis"), pydantic.Field(alias="RewardBasis")
    ]
    name: typing_extensions.Annotated[str, FieldMetadata(alias="Name"), pydantic.Field(alias="Name")]
    description: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Description"), pydantic.Field(alias="Description")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


AeProductBenefitRewardsTypes = typing_extensions.Annotated[
    typing.Union[
        AeProductBenefitRewardsTypes_Cashback,
        AeProductBenefitRewardsTypes_Points,
        AeProductBenefitRewardsTypes_ComplimentaryServices,
        AeProductBenefitRewardsTypes_Discounts,
        AeProductBenefitRewardsTypes_Lifestyle,
        AeProductBenefitRewardsTypes_Protection,
        AeProductBenefitRewardsTypes_Other,
    ],
    pydantic.Field(discriminator="type"),
]

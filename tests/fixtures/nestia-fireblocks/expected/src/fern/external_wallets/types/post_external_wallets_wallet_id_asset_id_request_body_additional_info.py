

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .post_external_wallets_wallet_id_asset_id_request_body_additional_info_additional_info import (
    PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfoAdditionalInfo,
)


class PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfo(UniversalBaseModel):
    additional_info: typing_extensions.Annotated[
        PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfoAdditionalInfo,
        FieldMetadata(alias="additionalInfo"),
        pydantic.Field(alias="additionalInfo"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

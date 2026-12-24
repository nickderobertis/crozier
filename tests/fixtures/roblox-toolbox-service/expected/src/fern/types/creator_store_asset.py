

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .creator_model_v2 import CreatorModelV2
from .creator_store_asset_asset import CreatorStoreAssetAsset
from .creator_store_product import CreatorStoreProduct
from .voting_model import VotingModel


class CreatorStoreAsset(UniversalBaseModel):
    """
    Representation of a creator store asset.
    """

    voting: typing.Optional[VotingModel] = pydantic.Field(default=None)
    """
    The asset's voting details.
    """

    creator: typing.Optional[CreatorModelV2] = pydantic.Field(default=None)
    """
    The asset creator's details.
    """

    creator_store_product: typing_extensions.Annotated[
        typing.Optional[CreatorStoreProduct],
        FieldMetadata(alias="creatorStoreProduct"),
        pydantic.Field(alias="creatorStoreProduct", description="The asset's product details."),
    ] = None
    """
    The asset's product details.
    """

    asset: typing.Optional[CreatorStoreAssetAsset] = pydantic.Field(default=None)
    """
    The asset information.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_type import AssetType


class AssetTypeTotal(UniversalBaseModel):
    asset_type: typing_extensions.Annotated[
        AssetType, FieldMetadata(alias="assetType"), pydantic.Field(alias="assetType")
    ]
    under_test: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="underTest"),
        pydantic.Field(
            alias="underTest", description="Total of assets that are assigned to a listing with a scope of 'in'."
        ),
    ]
    """
    Total of assets that are assigned to a listing with a scope of 'in'.
    """

    under_management: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="underManagement"),
        pydantic.Field(alias="underManagement", description="Total of assets owned by the organization."),
    ]
    """
    Total of assets owned by the organization.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

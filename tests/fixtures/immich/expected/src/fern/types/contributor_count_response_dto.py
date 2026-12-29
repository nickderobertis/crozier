

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ContributorCountResponseDto(UniversalBaseModel):
    asset_count: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="assetCount"),
        pydantic.Field(alias="assetCount", description="Number of assets contributed"),
    ]
    """
    Number of assets contributed
    """

    user_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="userId"), pydantic.Field(alias="userId", description="User ID")
    ]
    """
    User ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

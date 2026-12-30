

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_edit_action import AssetEditAction


class SyncAssetEditV1(UniversalBaseModel):
    action: AssetEditAction
    asset_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="assetId"), pydantic.Field(alias="assetId", description="Asset ID")
    ]
    """
    Asset ID
    """

    id: str = pydantic.Field()
    """
    Edit ID
    """

    parameters: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Edit parameters
    """

    sequence: int = pydantic.Field()
    """
    Edit sequence
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

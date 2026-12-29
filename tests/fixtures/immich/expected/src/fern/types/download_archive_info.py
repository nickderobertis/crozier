

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DownloadArchiveInfo(UniversalBaseModel):
    asset_ids: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="assetIds"),
        pydantic.Field(alias="assetIds", description="Asset IDs in this archive"),
    ]
    """
    Asset IDs in this archive
    """

    size: int = pydantic.Field()
    """
    Archive size in bytes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SyncAssetOcrDeleteV1(UniversalBaseModel):
    asset_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="assetId"),
        pydantic.Field(alias="assetId", description="Original asset ID of the deleted OCR entry"),
    ]
    """
    Original asset ID of the deleted OCR entry
    """

    deleted_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="deletedAt"),
        pydantic.Field(alias="deletedAt", description="Timestamp when the OCR entry was deleted"),
    ]
    """
    Timestamp when the OCR entry was deleted
    """

    id: str = pydantic.Field()
    """
    Audit row ID of the deleted OCR entry
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

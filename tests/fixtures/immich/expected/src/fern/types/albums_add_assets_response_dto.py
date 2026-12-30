

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .bulk_id_error_reason import BulkIdErrorReason


class AlbumsAddAssetsResponseDto(UniversalBaseModel):
    error: typing.Optional[BulkIdErrorReason] = None
    success: bool = pydantic.Field()
    """
    Operation success
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

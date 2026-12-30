

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AssetBulkUploadCheckItem(UniversalBaseModel):
    checksum: str = pydantic.Field()
    """
    Base64 or hex encoded SHA1 hash
    """

    id: str = pydantic.Field()
    """
    Client-side identifier echoed in the response to match results to inputs (e.g. filename)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

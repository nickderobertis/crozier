

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AssetMetadataUpsertItemDto(UniversalBaseModel):
    key: str = pydantic.Field()
    """
    Metadata key
    """

    value: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Metadata value (object)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

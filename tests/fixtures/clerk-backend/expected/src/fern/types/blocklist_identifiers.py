

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .blocklist_identifier import BlocklistIdentifier


class BlocklistIdentifiers(UniversalBaseModel):
    data: typing.List[BlocklistIdentifier]
    total_count: int = pydantic.Field()
    """
    Total number of blocklist identifiers
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

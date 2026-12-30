

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleCloudContentwarehouseV1SynonymSetSynonym(UniversalBaseModel):
    """
    Represents a list of words given by the customer All these words are synonyms of each other.
    """

    words: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    For example: sale, invoice, bill, order
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

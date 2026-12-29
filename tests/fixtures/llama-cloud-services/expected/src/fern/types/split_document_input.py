

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SplitDocumentInput(UniversalBaseModel):
    """
    Document input specification.
    """

    type: str = pydantic.Field()
    """
    Type of document input. Valid values are: file_id
    """

    value: str = pydantic.Field()
    """
    Document identifier.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .multiscale_pointer_index import MultiscalePointerIndex


class NlxDataSchemaByte(UniversalBaseModel):
    """
    A single byte, such as that from a utf8-encoded character sequence.
    """

    document: typing.Optional[MultiscalePointerIndex] = pydantic.Field(default=None)
    """
    The document that contains this character.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

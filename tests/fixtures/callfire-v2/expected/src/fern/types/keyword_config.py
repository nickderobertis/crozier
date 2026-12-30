

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .text_inbound_config import TextInboundConfig


class KeywordConfig(UniversalBaseModel):
    """
    ~
    """

    keyword: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    text_inbound_config: typing_extensions.Annotated[
        typing.Optional[TextInboundConfig],
        FieldMetadata(alias="textInboundConfig"),
        pydantic.Field(alias="textInboundConfig"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

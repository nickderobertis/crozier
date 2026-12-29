

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TextInboundConfig(UniversalBaseModel):
    """
    ~
    """

    forward_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="forwardEnabled"),
        pydantic.Field(alias="forwardEnabled", description="~"),
    ] = None
    """
    ~
    """

    forward_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="forwardNumber"),
        pydantic.Field(alias="forwardNumber", description="~"),
    ] = None
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

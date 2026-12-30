

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Keyword(UniversalBaseModel):
    """
    ~
    """

    keyword: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    number: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    short_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="shortCode"), pydantic.Field(alias="shortCode", description="~")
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

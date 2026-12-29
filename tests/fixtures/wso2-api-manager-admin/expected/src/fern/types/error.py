

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .error_list_item import ErrorListItem


class Error(UniversalBaseModel):
    code: int
    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A detail description about the error message.
    """

    error: typing.Optional[typing.List[ErrorListItem]] = pydantic.Field(default=None)
    """
    If there are more than one error list them out.
    For example, list out validation errors by each field.
    """

    message: str = pydantic.Field()
    """
    Error message.
    """

    more_info: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="moreInfo"),
        pydantic.Field(alias="moreInfo", description="Preferably an url with more details about the error."),
    ] = None
    """
    Preferably an url with more details about the error.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

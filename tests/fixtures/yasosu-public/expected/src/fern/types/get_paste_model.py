

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .content_type import ContentType
from .paste_user_permission import PasteUserPermission
from .text_content_type import TextContentType


class GetPasteModel(UniversalBaseModel):
    url: str = pydantic.Field()
    """
    The URL of the paste, which can be used to access it
    """

    content: str
    content_type: typing_extensions.Annotated[
        ContentType, FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ]
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]
    text_content_type: typing_extensions.Annotated[
        typing.Optional[TextContentType],
        FieldMetadata(alias="textContentType"),
        pydantic.Field(alias="textContentType"),
    ] = None
    code_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="codeLanguage"),
        pydantic.Field(alias="codeLanguage", description="Optional code language for syntax highlighting"),
    ] = None
    """
    Optional code language for syntax highlighting
    """

    permissions: typing.List[PasteUserPermission] = pydantic.Field()
    """
    Permissions of the current user for this paste
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

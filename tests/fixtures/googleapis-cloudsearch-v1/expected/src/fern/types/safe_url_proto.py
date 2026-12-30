

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SafeUrlProto(UniversalBaseModel):
    """
    Message containing a string that is safe to use in URL contexts in DOM APIs and HTML documents, where the URL context does not refer to a resource that loads code.
    """

    private_do_not_access_or_else_safe_url_wrapped_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="privateDoNotAccessOrElseSafeUrlWrappedValue"),
        pydantic.Field(
            alias="privateDoNotAccessOrElseSafeUrlWrappedValue",
            description="IMPORTANT: Never set or read this field, even from tests, it is private. See documentation at the top of .proto file for programming language packages with which to create or read this message.",
        ),
    ] = None
    """
    IMPORTANT: Never set or read this field, even from tests, it is private. See documentation at the top of .proto file for programming language packages with which to create or read this message.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

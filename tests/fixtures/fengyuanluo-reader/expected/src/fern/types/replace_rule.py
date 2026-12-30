

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ReplaceRule(UniversalBaseModel):
    id: int
    name: str
    group: typing.Optional[str] = None
    pattern: str
    replacement: str
    scope: typing.Optional[str] = None
    scope_title: typing_extensions.Annotated[
        bool, FieldMetadata(alias="scopeTitle"), pydantic.Field(alias="scopeTitle")
    ]
    scope_content: typing_extensions.Annotated[
        bool, FieldMetadata(alias="scopeContent"), pydantic.Field(alias="scopeContent")
    ]
    exclude_scope: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="excludeScope"), pydantic.Field(alias="excludeScope")
    ] = None
    is_enabled: typing_extensions.Annotated[bool, FieldMetadata(alias="isEnabled"), pydantic.Field(alias="isEnabled")]
    is_regex: typing_extensions.Annotated[bool, FieldMetadata(alias="isRegex"), pydantic.Field(alias="isRegex")]
    timeout_millisecond: typing_extensions.Annotated[
        int, FieldMetadata(alias="timeoutMillisecond"), pydantic.Field(alias="timeoutMillisecond")
    ]
    order: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

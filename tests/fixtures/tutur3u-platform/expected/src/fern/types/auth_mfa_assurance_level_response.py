

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AuthMfaAssuranceLevelResponse(UniversalBaseModel):
    current_level: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="currentLevel"), pydantic.Field(alias="currentLevel")
    ] = None
    next_level: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="nextLevel"), pydantic.Field(alias="nextLevel")
    ] = None
    current_authentication_methods: typing_extensions.Annotated[
        typing.List[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="currentAuthenticationMethods"),
        pydantic.Field(alias="currentAuthenticationMethods"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

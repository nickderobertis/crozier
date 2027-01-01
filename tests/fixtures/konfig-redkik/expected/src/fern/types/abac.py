

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .access_scope import AccessScope


class Abac(UniversalBaseModel):
    access_scopes: typing_extensions.Annotated[
        typing.List[AccessScope], FieldMetadata(alias="accessScopes"), pydantic.Field(alias="accessScopes")
    ]
    where: typing.Optional[typing.Dict[str, typing.Any]] = None
    restrictions: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .json_web_key import JsonWebKey


class JsonWebKeySet(UniversalBaseModel):
    keys: typing.Optional[typing.List[JsonWebKey]] = None
    json_web_keys: typing_extensions.Annotated[
        typing.Optional[typing.List[JsonWebKey]],
        FieldMetadata(alias="jsonWebKeys"),
        pydantic.Field(alias="jsonWebKeys"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

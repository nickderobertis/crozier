

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .managed_did_key_template import ManagedDidKeyTemplate
from .service import Service


class CreateManagedDidRequestDocumentTemplate(UniversalBaseModel):
    public_keys: typing_extensions.Annotated[
        typing.Optional[typing.List[ManagedDidKeyTemplate]],
        FieldMetadata(alias="publicKeys"),
        pydantic.Field(alias="publicKeys"),
    ] = None
    services: typing.Optional[typing.List[Service]] = None
    contexts: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

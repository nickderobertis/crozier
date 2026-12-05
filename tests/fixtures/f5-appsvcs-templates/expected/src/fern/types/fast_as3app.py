

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .fast_as3app_constants import FastAs3AppConstants
from .links_definition import LinksDefinition


class FastAs3App(UniversalBaseModel):
    """
    The resulting AS3 Application.
    """

    class_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="class"), pydantic.Field(alias="class")
    ] = None
    constants: typing.Optional[FastAs3AppConstants] = None
    links: typing_extensions.Annotated[
        typing.Optional[LinksDefinition], FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

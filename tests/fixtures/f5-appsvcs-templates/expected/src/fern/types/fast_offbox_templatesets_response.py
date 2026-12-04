

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .fast_offbox_templatesets_response_methods_item import FastOffboxTemplatesetsResponseMethodsItem
from .links_definition import LinksDefinition


class FastOffboxTemplatesetsResponse(UniversalBaseModel):
    """
    Offbox Templates response
    """

    links: typing_extensions.Annotated[
        typing.Optional[LinksDefinition], FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ] = None
    code: int
    methods: typing.List[FastOffboxTemplatesetsResponseMethodsItem] = pydantic.Field()
    """
    a list of methods executed for Offbox Templates management
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

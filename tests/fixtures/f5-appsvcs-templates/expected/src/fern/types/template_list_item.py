

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .fast_application_definition import FastApplicationDefinition


class TemplateListItem(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the template.
    """

    hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    The sha256 of the template source text.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Template description
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    A "pretty name" for the Template
    """

    apps_list: typing_extensions.Annotated[
        typing.Optional[typing.List[FastApplicationDefinition]],
        FieldMetadata(alias="appsList"),
        pydantic.Field(alias="appsList", description="A list of applications using the template."),
    ] = None
    """
    A list of applications using the template.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

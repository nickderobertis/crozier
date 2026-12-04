

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .parameters_definition import ParametersDefinition
from .template_http_forward import TemplateHttpForward


class Template(UniversalBaseModel):
    """
    An JSON-serialized, f5-fast-core Template object. All fields prefixed with an underscore should be treated as internal/private and only intended for Template.fromJson(). As such, they are not documented here.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    A "pretty name" for the Template
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Template description
    """

    definitions: typing.Optional[ParametersDefinition] = None
    target: typing.Optional[str] = pydantic.Field(default=None)
    """
    A hint to Template consumers about the intended purpose of the Template
    """

    template_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="templateText"),
        pydantic.Field(alias="templateText", description="A Mustache-templated string"),
    ] = None
    """
    A Mustache-templated string
    """

    default_parameters: typing_extensions.Annotated[
        typing.Optional[ParametersDefinition],
        FieldMetadata(alias="defaultParameters"),
        pydantic.Field(alias="defaultParameters"),
    ] = None
    source_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceType"),
        pydantic.Field(
            alias="sourceType",
            description='A hint on where templateText originated from (e.g., "MST" for loading via Template.loadMst())',
        ),
    ] = None
    """
    A hint on where templateText originated from (e.g., "MST" for loading via Template.loadMst())
    """

    source_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceText"),
        pydantic.Field(alias="sourceText", description="The raw text of the source the Template class parsed"),
    ] = None
    """
    The raw text of the source the Template class parsed
    """

    source_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceHash"),
        pydantic.Field(
            alias="sourceHash",
            description="A sha256 hash of the sourceText (useful for determining if a Template has changed)",
        ),
    ] = None
    """
    A sha256 hash of the sourceText (useful for determining if a Template has changed)
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentType"),
        pydantic.Field(alias="contentType", description="A MIME type for the intended output of Template.render()"),
    ] = None
    """
    A MIME type for the intended output of Template.render()
    """

    http_forward: typing_extensions.Annotated[
        typing.Optional[TemplateHttpForward],
        FieldMetadata(alias="httpForward"),
        pydantic.Field(
            alias="httpForward",
            description="Information for forwarding the rendered result to an HTTP endpoint. Either a URL string or an Axios config object",
        ),
    ] = None
    """
    Information for forwarding the rendered result to an HTTP endpoint. Either a URL string or an Axios config object
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

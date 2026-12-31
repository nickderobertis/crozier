

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .application_suggestion_application_type import ApplicationSuggestionApplicationType
from .application_suggestion_type_slug import ApplicationSuggestionTypeSlug


class ApplicationSuggestion(UniversalBaseModel):
    """
    A suggested application the citizen can submit, with its target period.
    """

    type_slug: typing_extensions.Annotated[
        typing.Optional[ApplicationSuggestionTypeSlug],
        FieldMetadata(alias="typeSlug"),
        pydantic.Field(alias="typeSlug", description="The errand type slug to create the application against"),
    ] = None
    """
    The errand type slug to create the application against
    """

    application_type: typing_extensions.Annotated[
        typing.Optional[ApplicationSuggestionApplicationType],
        FieldMetadata(alias="applicationType"),
        pydantic.Field(alias="applicationType", description="The application type the slug maps to"),
    ] = None
    """
    The application type the slug maps to
    """

    period_month: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="periodMonth"),
        pydantic.Field(
            alias="periodMonth",
            description="Month (1-12) the suggested application concerns. Null for a new application, which has no prior period.",
        ),
    ] = None
    """
    Month (1-12) the suggested application concerns. Null for a new application, which has no prior period.
    """

    period_year: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="periodYear"),
        pydantic.Field(
            alias="periodYear", description="Year the suggested application concerns. Null for a new application."
        ),
    ] = None
    """
    Year the suggested application concerns. Null for a new application.
    """

    recommended: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True for the primary suggestion the citizen should be guided towards
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable Swedish label for the suggestion
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Swedish explanation of when this application type applies, shown to the citizen next to the label. Null when no wording has been agreed for the type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

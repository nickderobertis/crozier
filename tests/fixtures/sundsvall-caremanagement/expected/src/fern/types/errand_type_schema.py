

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .decision_option import DecisionOption
from .field_descriptor import FieldDescriptor
from .role_definition import RoleDefinition
from .status_definition import StatusDefinition


class ErrandTypeSchema(UniversalBaseModel):
    """
    Form descriptor for an errand type slug — statuses, roles and the fields its data payload should carry.
    """

    type_slug: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="typeSlug"),
        pydantic.Field(alias="typeSlug", description="The errand type slug"),
    ] = None
    """
    The errand type slug
    """

    application_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="applicationType"),
        pydantic.Field(
            alias="applicationType",
            description="The application-type variant the slug maps to, when the type exposes one; null otherwise",
        ),
    ] = None
    """
    The application-type variant the slug maps to, when the type exposes one; null otherwise
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="Human-readable display name of the type"),
    ] = None
    """
    Human-readable display name of the type
    """

    statuses: typing.Optional[typing.List[StatusDefinition]] = pydantic.Field(default=None)
    """
    Allowed statuses for the type — code plus human-readable display name, in lifecycle order
    """

    roles: typing.Optional[typing.List[RoleDefinition]] = pydantic.Field(default=None)
    """
    Stakeholder roles valid for the type
    """

    fields: typing.Optional[typing.List[FieldDescriptor]] = pydantic.Field(default=None)
    """
    The fields the type's data payload should carry, as form guidance
    """

    decision_options: typing_extensions.Annotated[
        typing.Optional[typing.List[DecisionOption]],
        FieldMetadata(alias="decisionOptions"),
        pydantic.Field(
            alias="decisionOptions",
            description="The allowed decision outcomes (decision alternatives) a caseworker may record on the type; empty when the type defines none",
        ),
    ] = None
    """
    The allowed decision outcomes (decision alternatives) a caseworker may record on the type; empty when the type defines none
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

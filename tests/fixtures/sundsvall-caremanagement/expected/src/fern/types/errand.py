

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Errand(UniversalBaseModel):
    """
    Errand envelope
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier of the errand
    """

    municipality_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="municipalityId"),
        pydantic.Field(alias="municipalityId", description="Municipality id"),
    ] = None
    """
    Municipality id
    """

    namespace: typing.Optional[str] = pydantic.Field(default=None)
    """
    Namespace
    """

    errand_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errandNumber"),
        pydantic.Field(alias="errandNumber", description="Human-readable errand number"),
    ] = None
    """
    Human-readable errand number
    """

    type_slug: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="typeSlug"),
        pydantic.Field(
            alias="typeSlug",
            description="Errand type slug. Types whose module owns a dedicated create endpoint (e.g. financial-assistance) are rejected on this generic endpoint and must be created through that endpoint; any other slug is accepted as-is.",
        ),
    ] = None
    """
    Errand type slug. Types whose module owns a dedicated create endpoint (e.g. financial-assistance) are rejected on this generic endpoint and must be created through that endpoint; any other slug is accepted as-is.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title for the errand
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    Status of the errand
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the errand
    """

    priority: typing.Optional[str] = pydantic.Field(default=None)
    """
    Priority of the errand
    """

    reporter_user_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="reporterUserId"),
        pydantic.Field(alias="reporterUserId", description="User id of the reporter"),
    ] = None
    """
    User id of the reporter
    """

    assigned_user_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="assignedUserId"),
        pydantic.Field(alias="assignedUserId", description="User id of the assignee"),
    ] = None
    """
    User id of the assignee
    """

    applicant_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="applicantName"),
        pydantic.Field(
            alias="applicantName",
            description="Denormalized display name of the errand's applicant, maintained from the APPLICANT stakeholder. Sortable and searchable on the errand list (e.g. ?sort=applicantName,asc). Null for errand types with no applicant.",
        ),
    ] = None
    """
    Denormalized display name of the errand's applicant, maintained from the APPLICANT stakeholder. Sortable and searchable on the errand list (e.g. ?sort=applicantName,asc). Null for errand types with no applicant.
    """

    process_definition_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="processDefinitionName"),
        pydantic.Field(
            alias="processDefinitionName",
            description="Name of the Operaton process definition associated with the errand. Recorded on the errand; the core create endpoint does not itself start a process — process start, when applicable, is handled per errand type by a type module reacting to the errand-created domain event.",
        ),
    ] = None
    """
    Name of the Operaton process definition associated with the errand. Recorded on the errand; the core create endpoint does not itself start a process — process start, when applicable, is handled per errand type by a type module reacting to the errand-created domain event.
    """

    process_instance_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="processInstanceId"),
        pydantic.Field(
            alias="processInstanceId", description="Id of the Operaton process instance started for this errand"
        ),
    ] = None
    """
    Id of the Operaton process instance started for this errand
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Created timestamp
    """

    modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Modified timestamp
    """

    touched: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Touched timestamp
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

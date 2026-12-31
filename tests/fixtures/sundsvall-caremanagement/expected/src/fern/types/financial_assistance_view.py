

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .decision import Decision
from .financial_assistance_data import FinancialAssistanceData
from .section_approvals import SectionApprovals


class FinancialAssistanceView(UniversalBaseModel):
    """
    A financial assistance errand with its typed application payload.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique id
    """

    errand_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errandNumber"),
        pydantic.Field(alias="errandNumber", description="Errand number"),
    ] = None
    """
    Errand number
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

    type_slug: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="typeSlug"), pydantic.Field(alias="typeSlug", description="Type slug")
    ] = None
    """
    Type slug
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title of the errand
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    Status of the errand
    """

    priority: typing.Optional[str] = pydantic.Field(default=None)
    """
    Priority of the errand
    """

    reporter_user_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="reporterUserId"),
        pydantic.Field(alias="reporterUserId", description="Id of the reporting user"),
    ] = None
    """
    Id of the reporting user
    """

    assigned_user_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="assignedUserId"),
        pydantic.Field(alias="assignedUserId", description="Id of the assigned user"),
    ] = None
    """
    Id of the assigned user
    """

    process_instance_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="processInstanceId"),
        pydantic.Field(alias="processInstanceId", description="Id of the started process instance"),
    ] = None
    """
    Id of the started process instance
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Created
    """

    modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Modified
    """

    touched: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Touched
    """

    last_daily_run_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastDailyRunAt"),
        pydantic.Field(
            alias="lastDailyRunAt",
            description="When the financial assistance process last ran its daily loop for this errand (the calculation /prepare step). Null until the first loop has run.",
        ),
    ] = None
    """
    When the financial assistance process last ran its daily loop for this errand (the calculation /prepare step). Null until the first loop has run.
    """

    data: typing.Optional[FinancialAssistanceData] = pydantic.Field(default=None)
    """
    The typed financial assistance application payload
    """

    recommendation: typing.Optional[Decision] = pydantic.Field(default=None)
    """
    The most recent automated recommendation on the errand (the latest RECOMMENDATION decision the caseworker reviews), or null when none has been produced. Carries the recommended value and, when the pipeline has computed it, the recommended amount/period to prefill the Decision form.
    """

    section_approvals: typing_extensions.Annotated[
        typing.Optional[SectionApprovals],
        FieldMetadata(alias="sectionApprovals"),
        pydantic.Field(
            alias="sectionApprovals",
            description="The caseworker approval state of the three financial assistance view sections (calculation, payment, decision) — whether each has been verified as approved. Always present with all three sections.",
        ),
    ] = None
    """
    The caseworker approval state of the three financial assistance view sections (calculation, payment, decision) — whether each has been verified as approved. Always present with all three sections.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

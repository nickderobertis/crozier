

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset import Asset
from .child import Child
from .cost import Cost
from .financial_assistance_data_application_type import FinancialAssistanceDataApplicationType
from .financial_assistance_data_housing_form import FinancialAssistanceDataHousingForm
from .financial_assistance_data_marital_status import FinancialAssistanceDataMaritalStatus
from .financial_assistance_data_norm_type_item import FinancialAssistanceDataNormTypeItem
from .financial_assistance_data_period_choice import FinancialAssistanceDataPeriodChoice
from .income import Income
from .job_application import JobApplication
from .pending_benefit import PendingBenefit
from .person import Person
from .planned_activity import PlannedActivity
from .planning import Planning


class FinancialAssistanceData(UniversalBaseModel):
    """
    The typed financial assistance application payload.
    """

    application_type: typing_extensions.Annotated[
        typing.Optional[FinancialAssistanceDataApplicationType],
        FieldMetadata(alias="applicationType"),
        pydantic.Field(alias="applicationType", description="The type of application"),
    ] = None
    """
    The type of application
    """

    marital_status: typing_extensions.Annotated[
        typing.Optional[FinancialAssistanceDataMaritalStatus],
        FieldMetadata(alias="maritalStatus"),
        pydantic.Field(alias="maritalStatus", description="Marital status of the applicant"),
    ] = None
    """
    Marital status of the applicant
    """

    period_month: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="periodMonth"),
        pydantic.Field(alias="periodMonth", description="The month the application period concerns"),
    ] = None
    """
    The month the application period concerns
    """

    period_year: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="periodYear"),
        pydantic.Field(alias="periodYear", description="The year the application period concerns"),
    ] = None
    """
    The year the application period concerns
    """

    period_choice: typing_extensions.Annotated[
        typing.Optional[FinancialAssistanceDataPeriodChoice],
        FieldMetadata(alias="periodChoice"),
        pydantic.Field(alias="periodChoice", description="Choice of application period"),
    ] = None
    """
    Choice of application period
    """

    norm_type: typing_extensions.Annotated[
        typing.Optional[typing.List[FinancialAssistanceDataNormTypeItem]],
        FieldMetadata(alias="normType"),
        pydantic.Field(alias="normType"),
    ] = None
    other_benefit_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="otherBenefitDescription"),
        pydantic.Field(alias="otherBenefitDescription", description="Description of the other benefit"),
    ] = None
    """
    Description of the other benefit
    """

    livelihood_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="livelihoodDescription"),
        pydantic.Field(alias="livelihoodDescription", description="Description of the applicant's livelihood"),
    ] = None
    """
    Description of the applicant's livelihood
    """

    has_children_under21: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasChildrenUnder21"),
        pydantic.Field(alias="hasChildrenUnder21", description="Whether the household has children under 21"),
    ] = None
    """
    Whether the household has children under 21
    """

    children_residence_changed: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="childrenResidenceChanged"),
        pydantic.Field(
            alias="childrenResidenceChanged", description="Whether the children's residence situation has changed"
        ),
    ] = None
    """
    Whether the children's residence situation has changed
    """

    children_residence_change_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="childrenResidenceChangeDescription"),
        pydantic.Field(
            alias="childrenResidenceChangeDescription", description="Description of the change in children's residence"
        ),
    ] = None
    """
    Description of the change in children's residence
    """

    housing_form: typing_extensions.Annotated[
        typing.Optional[FinancialAssistanceDataHousingForm],
        FieldMetadata(alias="housingForm"),
        pydantic.Field(alias="housingForm", description="The household's housing form"),
    ] = None
    """
    The household's housing form
    """

    housing_person_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="housingPersonCount"),
        pydantic.Field(
            alias="housingPersonCount",
            description="Total number of persons (adults and children) living in the housing",
        ),
    ] = None
    """
    Total number of persons (adults and children) living in the housing
    """

    housing_rooms_plus_kitchen: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="housingRoomsPlusKitchen"),
        pydantic.Field(alias="housingRoomsPlusKitchen", description="Number of rooms plus kitchen"),
    ] = None
    """
    Number of rooms plus kitchen
    """

    housing_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="housingDescription"),
        pydantic.Field(alias="housingDescription", description="Free text description of the housing"),
    ] = None
    """
    Free text description of the housing
    """

    housing_changed: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="housingChanged"),
        pydantic.Field(alias="housingChanged", description="Whether the housing situation has changed"),
    ] = None
    """
    Whether the housing situation has changed
    """

    housing_change_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="housingChangeDescription"),
        pydantic.Field(alias="housingChangeDescription", description="Description of the housing change"),
    ] = None
    """
    Description of the housing change
    """

    has_incomes: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasIncomes"),
        pydantic.Field(alias="hasIncomes", description="Whether the household has incomes"),
    ] = None
    """
    Whether the household has incomes
    """

    has_pending_benefits: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasPendingBenefits"),
        pydantic.Field(alias="hasPendingBenefits", description="Whether the household has pending benefits"),
    ] = None
    """
    Whether the household has pending benefits
    """

    has_assets: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasAssets"),
        pydantic.Field(alias="hasAssets", description="Whether the household has assets"),
    ] = None
    """
    Whether the household has assets
    """

    stays_in_municipality: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="staysInMunicipality"),
        pydantic.Field(alias="staysInMunicipality", description="Whether the applicant stays in the municipality"),
    ] = None
    """
    Whether the applicant stays in the municipality
    """

    stay_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stayDescription"),
        pydantic.Field(alias="stayDescription", description="Description of the applicant's stay"),
    ] = None
    """
    Description of the applicant's stay
    """

    attestation: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the applicant has attested the application
    """

    attested_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="attestedAt"),
        pydantic.Field(alias="attestedAt", description="When the application was attested"),
    ] = None
    """
    When the application was attested
    """

    children: typing.Optional[typing.List[Child]] = pydantic.Field(default=None)
    """
    Children included in the application
    """

    costs: typing.Optional[typing.List[Cost]] = pydantic.Field(default=None)
    """
    Costs applied for
    """

    incomes: typing.Optional[typing.List[Income]] = pydantic.Field(default=None)
    """
    Incomes reported
    """

    pending_benefits: typing_extensions.Annotated[
        typing.Optional[typing.List[PendingBenefit]],
        FieldMetadata(alias="pendingBenefits"),
        pydantic.Field(alias="pendingBenefits", description="Pending benefits"),
    ] = None
    """
    Pending benefits
    """

    assets: typing.Optional[typing.List[Asset]] = pydantic.Field(default=None)
    """
    Assets owned
    """

    persons: typing.Optional[typing.List[Person]] = pydantic.Field(default=None)
    """
    Persons on the application
    """

    plannings: typing.Optional[typing.List[Planning]] = pydantic.Field(default=None)
    """
    Plannings towards self-sufficiency
    """

    planned_activities: typing_extensions.Annotated[
        typing.Optional[typing.List[PlannedActivity]],
        FieldMetadata(alias="plannedActivities"),
        pydantic.Field(alias="plannedActivities", description="Planned activities"),
    ] = None
    """
    Planned activities
    """

    job_applications: typing_extensions.Annotated[
        typing.Optional[typing.List[JobApplication]],
        FieldMetadata(alias="jobApplications"),
        pydantic.Field(alias="jobApplications", description="Job applications"),
    ] = None
    """
    Job applications
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

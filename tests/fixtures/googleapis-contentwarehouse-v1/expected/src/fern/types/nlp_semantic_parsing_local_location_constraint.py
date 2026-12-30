

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_local_amenities import NlpSemanticParsingLocalAmenities
from .nlp_semantic_parsing_local_chain_member_constraint import NlpSemanticParsingLocalChainMemberConstraint
from .nlp_semantic_parsing_local_cuisine_constraint import NlpSemanticParsingLocalCuisineConstraint
from .nlp_semantic_parsing_local_ev_charging_station_connector_constraint import (
    NlpSemanticParsingLocalEvChargingStationConnectorConstraint,
)
from .nlp_semantic_parsing_local_ev_charging_station_payment_constraint import (
    NlpSemanticParsingLocalEvChargingStationPaymentConstraint,
)
from .nlp_semantic_parsing_local_ev_charging_station_speed_constraint import (
    NlpSemanticParsingLocalEvChargingStationSpeedConstraint,
)
from .nlp_semantic_parsing_local_gcid_constraint import NlpSemanticParsingLocalGcidConstraint
from .nlp_semantic_parsing_local_health_insurance_constraint import NlpSemanticParsingLocalHealthInsuranceConstraint
from .nlp_semantic_parsing_local_hyper_reliable_data import NlpSemanticParsingLocalHyperReliableData
from .nlp_semantic_parsing_local_location_constraint_vaccine_type import (
    NlpSemanticParsingLocalLocationConstraintVaccineType,
)
from .nlp_semantic_parsing_local_menu_item import NlpSemanticParsingLocalMenuItem
from .nlp_semantic_parsing_local_price_constraint import NlpSemanticParsingLocalPriceConstraint
from .nlp_semantic_parsing_local_quality_constraint import NlpSemanticParsingLocalQualityConstraint
from .nlp_semantic_parsing_local_room_constraint import NlpSemanticParsingLocalRoomConstraint
from .nlp_semantic_parsing_local_scalable_attribute import NlpSemanticParsingLocalScalableAttribute
from .nlp_semantic_parsing_local_service_constraint import NlpSemanticParsingLocalServiceConstraint
from .nlp_semantic_parsing_local_visit_history_constraint import NlpSemanticParsingLocalVisitHistoryConstraint


class NlpSemanticParsingLocalLocationConstraint(UniversalBaseModel):
    """
    All the possible location constraints. This message is associated with a location and can be nested accordingly. E.g., for a compound location the constraint may be associated with the entire location or with either of the two internal locations (loc_1 and loc_2). There is an implicit AND relation between the different constraints. Next ID: 26.
    """

    amenities: typing.Optional[NlpSemanticParsingLocalAmenities] = pydantic.Field(default=None)
    """
    LINT.IfChange
    """

    chain_member: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalChainMemberConstraint],
        FieldMetadata(alias="chainMember"),
        pydantic.Field(alias="chainMember"),
    ] = None
    cuisine: typing.Optional[NlpSemanticParsingLocalCuisineConstraint] = None
    evcs_connector_constraint: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalEvChargingStationConnectorConstraint],
        FieldMetadata(alias="evcsConnectorConstraint"),
        pydantic.Field(
            alias="evcsConnectorConstraint",
            description="Used for populating ElectricVehicleConnectorRefinement from QBF go/evcs-qbf-connector",
        ),
    ] = None
    """
    Used for populating ElectricVehicleConnectorRefinement from QBF go/evcs-qbf-connector
    """

    evcs_payment_constraint: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalEvChargingStationPaymentConstraint],
        FieldMetadata(alias="evcsPaymentConstraint"),
        pydantic.Field(
            alias="evcsPaymentConstraint",
            description="Used for populating ElectricVehiclePaymentRefinement from QBF go/evcs-qbf-payment",
        ),
    ] = None
    """
    Used for populating ElectricVehiclePaymentRefinement from QBF go/evcs-qbf-payment
    """

    evcs_speed_constraint: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalEvChargingStationSpeedConstraint],
        FieldMetadata(alias="evcsSpeedConstraint"),
        pydantic.Field(alias="evcsSpeedConstraint"),
    ] = None
    gcid_constraint: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalGcidConstraint],
        FieldMetadata(alias="gcidConstraint"),
        pydantic.Field(
            alias="gcidConstraint",
            description="Used for GCID filter. Unlike other grammar, for now this is populated in Superroot (currently based on QBLD classification, and an allowlist of GCID).",
        ),
    ] = None
    """
    Used for GCID filter. Unlike other grammar, for now this is populated in Superroot (currently based on QBLD classification, and an allowlist of GCID).
    """

    health_insurance: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalHealthInsuranceConstraint],
        FieldMetadata(alias="healthInsurance"),
        pydantic.Field(alias="healthInsurance", description="Used for health insurance filter populator."),
    ] = None
    """
    Used for health insurance filter populator.
    """

    hyper_reliable_data: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalHyperReliableData],
        FieldMetadata(alias="hyperReliableData"),
        pydantic.Field(
            alias="hyperReliableData",
            description="Some constraints are also hyper-reliable, such as [brunch] and [coffee].",
        ),
    ] = None
    """
    Some constraints are also hyper-reliable, such as [brunch] and [coffee].
    """

    menu_item: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalMenuItem],
        FieldMetadata(alias="menuItem"),
        pydantic.Field(alias="menuItem"),
    ] = None
    new: typing.Optional[bool] = None
    num_bytes: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numBytes"), pydantic.Field(alias="numBytes")
    ] = None
    open24hours: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="open24Hours"), pydantic.Field(alias="open24Hours")
    ] = None
    price: typing.Optional[NlpSemanticParsingLocalPriceConstraint] = None
    quality: typing.Optional[NlpSemanticParsingLocalQualityConstraint] = None
    rooms: typing.Optional[NlpSemanticParsingLocalRoomConstraint] = None
    scalable_attribute: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalScalableAttribute],
        FieldMetadata(alias="scalableAttribute"),
        pydantic.Field(alias="scalableAttribute"),
    ] = None
    service: typing.Optional[NlpSemanticParsingLocalServiceConstraint] = None
    start_byte: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startByte"),
        pydantic.Field(
            alias="startByte",
            description="The span, in the raw input, which corresponds to this constraint, expressed as a byte offset and byte size.",
        ),
    ] = None
    """
    The span, in the raw input, which corresponds to this constraint, expressed as a byte offset and byte size.
    """

    text: typing.Optional[str] = None
    ungrounded_constraint: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ungroundedConstraint"),
        pydantic.Field(alias="ungroundedConstraint", description="Experimental, may change."),
    ] = None
    """
    Experimental, may change.
    """

    unspecified: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Used to remove all constraints, e.g. [forget all the filters]
    """

    vaccine_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalLocationConstraintVaccineType],
        FieldMetadata(alias="vaccineType"),
        pydantic.Field(alias="vaccineType", description="Used for vaccine refinement: go/covid-vaccine-refinement."),
    ] = None
    """
    Used for vaccine refinement: go/covid-vaccine-refinement.
    """

    visit_history: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalVisitHistoryConstraint],
        FieldMetadata(alias="visitHistory"),
        pydantic.Field(alias="visitHistory"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

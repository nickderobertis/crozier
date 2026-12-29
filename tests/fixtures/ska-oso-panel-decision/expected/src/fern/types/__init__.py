



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .aa2low import Aa2Low
    from .aa2mid import Aa2Mid
    from .alt_az_coordinates import AltAzCoordinates
    from .angle_units import AngleUnits
    from .aperture import Aperture
    from .author import Author
    from .basic_capabilities_low import BasicCapabilitiesLow
    from .basic_capabilities_mid import BasicCapabilitiesMid
    from .beam import Beam
    from .beam_beam_coordinate import (
        BeamBeamCoordinate,
        BeamBeamCoordinate_Altaz,
        BeamBeamCoordinate_Galactic,
        BeamBeamCoordinate_Icrs,
        BeamBeamCoordinate_Special,
    )
    from .body_get_proposals_batch_ska_oso_services_oso_api_v5pht_prsls_batch_post import (
        BodyGetProposalsBatchSkaOsoServicesOsoApiV5PhtPrslsBatchPost,
    )
    from .capabilities import Capabilities
    from .channel_averaging_factor import ChannelAveragingFactor
    from .common_configuration import CommonConfiguration
    from .configuration import Configuration
    from .conflict import Conflict
    from .coordinates_offset import CoordinatesOffset
    from .correlation import Correlation
    from .correlation_spw_configuration import CorrelationSpwConfiguration
    from .cross_scan_parameters import CrossScanParameters
    from .csp_configuration import CspConfiguration
    from .cycle_information import CycleInformation
    from .cycle_policies import CyclePolicies
    from .data_product_sdp import DataProductSdp
    from .data_product_src import DataProductSrc
    from .dish_allocation import DishAllocation
    from .document import Document
    from .email_request import EmailRequest
    from .equatorial import Equatorial
    from .equatorial_response import EquatorialResponse
    from .feasibility_status import FeasibilityStatus
    from .filesystem_script import FilesystemScript
    from .five_point_parameters import FivePointParameters
    from .frequency_band import FrequencyBand
    from .galactic import Galactic
    from .galactic_coordinates import GalacticCoordinates
    from .galactic_response import GalacticResponse
    from .git_script import GitScript
    from .http_validation_error import HttpValidationError
    from .icrs_coordinates import IcrsCoordinates
    from .info import Info
    from .inline_script import InlineScript
    from .integration import Integration
    from .investigator import Investigator
    from .low import Low
    from .low_array import LowArray
    from .low_cbf_configuration import LowCbfConfiguration
    from .low_configuration import LowConfiguration
    from .mccs_allocation import MccsAllocation
    from .metadata import Metadata
    from .mid import Mid
    from .mid_array import MidArray
    from .mid_cbf_configuration import MidCbfConfiguration
    from .mid_configuration import MidConfiguration
    from .observation_sets import ObservationSets
    from .observation_sets_array_details import (
        ObservationSetsArrayDetails,
        ObservationSetsArrayDetails_SkaLow,
        ObservationSetsArrayDetails_SkaMid,
    )
    from .observation_type_details import ObservationTypeDetails
    from .observatory_policy import ObservatoryPolicy
    from .observing_block import ObservingBlock
    from .osd_data_model import OsdDataModel
    from .panel import Panel
    from .panel_create_request import PanelCreateRequest
    from .panel_create_response import PanelCreateResponse
    from .panel_decision import PanelDecision
    from .panel_review import PanelReview
    from .panel_review_review_type import (
        PanelReviewReviewType,
        PanelReviewReviewType_ScienceReview,
        PanelReviewReviewType_TechnicalReview,
    )
    from .panel_review_status import PanelReviewStatus
    from .pointed_mosaic_parameters import PointedMosaicParameters
    from .pointing_correction import PointingCorrection
    from .pointing_kind import PointingKind
    from .pointing_pattern import PointingPattern
    from .pointing_pattern_parameters_item import (
        PointingPatternParametersItem,
        PointingPatternParametersItem_CrossScanParameters,
        PointingPatternParametersItem_FivePointParameters,
        PointingPatternParametersItem_PointedMosaicParameters,
        PointingPatternParametersItem_RasterParameters,
        PointingPatternParametersItem_SinglePointParameters,
        PointingPatternParametersItem_SpiralParameters,
        PointingPatternParametersItem_StarRasterParameters,
    )
    from .prj_sbd_link_response import PrjSbdLinkResponse
    from .project import Project
    from .proposal import Proposal
    from .proposal_access import ProposalAccess
    from .proposal_access_by_proposal_response import ProposalAccessByProposalResponse
    from .proposal_access_create import ProposalAccessCreate
    from .proposal_access_response import ProposalAccessResponse
    from .proposal_assignment import ProposalAssignment
    from .proposal_create import ProposalCreate
    from .proposal_info import ProposalInfo
    from .proposal_permissions import ProposalPermissions
    from .proposal_project_details import ProposalProjectDetails
    from .proposal_report_response import ProposalReportResponse
    from .proposal_role import ProposalRole
    from .proposal_status import ProposalStatus
    from .pss_configuration import PssConfiguration
    from .pst_configuration import PstConfiguration
    from .pst_spw_configuration import PstSpwConfiguration
    from .python_arguments import PythonArguments
    from .quantity import Quantity
    from .radial_velocity import RadialVelocity
    from .radial_velocity_definition import RadialVelocityDefinition
    from .radial_velocity_quantity import RadialVelocityQuantity
    from .radial_velocity_quantity_unit import RadialVelocityQuantityUnit
    from .radial_velocity_reference_frame import RadialVelocityReferenceFrame
    from .raster_parameters import RasterParameters
    from .receiver_band import ReceiverBand
    from .receiver_information import ReceiverInformation
    from .recommendation import Recommendation
    from .reference_frame import ReferenceFrame
    from .result import Result
    from .result_result import ResultResult, ResultResult_IntegrationTime, ResultResult_Sensitivity
    from .results_type import ResultsType
    from .review_status import ReviewStatus
    from .reviewer_assignment import ReviewerAssignment
    from .reviewer_status import ReviewerStatus
    from .sb_definition import SbDefinition
    from .sb_definition_activities_value import (
        SbDefinitionActivitiesValue,
        SbDefinitionActivitiesValue_Filesystem,
        SbDefinitionActivitiesValue_Git,
        SbDefinitionActivitiesValue_Inline,
    )
    from .scan_definition import ScanDefinition
    from .science_programme import ScienceProgramme
    from .science_review import ScienceReview
    from .sdp_configuration import SdpConfiguration
    from .sdp_script import SdpScript
    from .sensitivity import Sensitivity
    from .single_point_parameters import SinglePointParameters
    from .ska_oso_pdm_proposal_info_proposal_type import SkaOsoPdmProposalInfoProposalType
    from .ska_oso_pdm_sb_definition_csp_midcbf_band5b_subband import SkaOsoPdmSbDefinitionCspMidcbfBand5BSubband
    from .ska_oso_services_common_osdmapper_band5b_subband import SkaOsoServicesCommonOsdmapperBand5BSubband
    from .ska_oso_services_pht_models_schemas_proposal_type import SkaOsoServicesPhtModelsSchemasProposalType
    from .solar_system_object_name import SolarSystemObjectName
    from .special_coordinates import SpecialCoordinates
    from .spiral_parameters import SpiralParameters
    from .star_raster_parameters import StarRasterParameters
    from .sub_array_low import SubArrayLow
    from .subarray import Subarray
    from .subarray_beam_configuration import SubarrayBeamConfiguration
    from .subarray_configuration import SubarrayConfiguration
    from .subarray_receptors_item import SubarrayReceptorsItem
    from .subband import Subband
    from .supplied import Supplied
    from .surface_brightness_sensitivity import SurfaceBrightnessSensitivity
    from .synthesized_beam_size import SynthesizedBeamSize
    from .target import Target
    from .target_reference_coordinate import (
        TargetReferenceCoordinate,
        TargetReferenceCoordinate_Altaz,
        TargetReferenceCoordinate_Galactic,
        TargetReferenceCoordinate_Icrs,
        TargetReferenceCoordinate_Special,
    )
    from .technical_review import TechnicalReview
    from .telescope_capabilities import TelescopeCapabilities
    from .telescope_type import TelescopeType
    from .tied_array_beams import TiedArrayBeams
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
    from .validation_response import ValidationResponse
_dynamic_imports: typing.Dict[str, str] = {
    "Aa2Low": ".aa2low",
    "Aa2Mid": ".aa2mid",
    "AltAzCoordinates": ".alt_az_coordinates",
    "AngleUnits": ".angle_units",
    "Aperture": ".aperture",
    "Author": ".author",
    "BasicCapabilitiesLow": ".basic_capabilities_low",
    "BasicCapabilitiesMid": ".basic_capabilities_mid",
    "Beam": ".beam",
    "BeamBeamCoordinate": ".beam_beam_coordinate",
    "BeamBeamCoordinate_Altaz": ".beam_beam_coordinate",
    "BeamBeamCoordinate_Galactic": ".beam_beam_coordinate",
    "BeamBeamCoordinate_Icrs": ".beam_beam_coordinate",
    "BeamBeamCoordinate_Special": ".beam_beam_coordinate",
    "BodyGetProposalsBatchSkaOsoServicesOsoApiV5PhtPrslsBatchPost": ".body_get_proposals_batch_ska_oso_services_oso_api_v5pht_prsls_batch_post",
    "Capabilities": ".capabilities",
    "ChannelAveragingFactor": ".channel_averaging_factor",
    "CommonConfiguration": ".common_configuration",
    "Configuration": ".configuration",
    "Conflict": ".conflict",
    "CoordinatesOffset": ".coordinates_offset",
    "Correlation": ".correlation",
    "CorrelationSpwConfiguration": ".correlation_spw_configuration",
    "CrossScanParameters": ".cross_scan_parameters",
    "CspConfiguration": ".csp_configuration",
    "CycleInformation": ".cycle_information",
    "CyclePolicies": ".cycle_policies",
    "DataProductSdp": ".data_product_sdp",
    "DataProductSrc": ".data_product_src",
    "DishAllocation": ".dish_allocation",
    "Document": ".document",
    "EmailRequest": ".email_request",
    "Equatorial": ".equatorial",
    "EquatorialResponse": ".equatorial_response",
    "FeasibilityStatus": ".feasibility_status",
    "FilesystemScript": ".filesystem_script",
    "FivePointParameters": ".five_point_parameters",
    "FrequencyBand": ".frequency_band",
    "Galactic": ".galactic",
    "GalacticCoordinates": ".galactic_coordinates",
    "GalacticResponse": ".galactic_response",
    "GitScript": ".git_script",
    "HttpValidationError": ".http_validation_error",
    "IcrsCoordinates": ".icrs_coordinates",
    "Info": ".info",
    "InlineScript": ".inline_script",
    "Integration": ".integration",
    "Investigator": ".investigator",
    "Low": ".low",
    "LowArray": ".low_array",
    "LowCbfConfiguration": ".low_cbf_configuration",
    "LowConfiguration": ".low_configuration",
    "MccsAllocation": ".mccs_allocation",
    "Metadata": ".metadata",
    "Mid": ".mid",
    "MidArray": ".mid_array",
    "MidCbfConfiguration": ".mid_cbf_configuration",
    "MidConfiguration": ".mid_configuration",
    "ObservationSets": ".observation_sets",
    "ObservationSetsArrayDetails": ".observation_sets_array_details",
    "ObservationSetsArrayDetails_SkaLow": ".observation_sets_array_details",
    "ObservationSetsArrayDetails_SkaMid": ".observation_sets_array_details",
    "ObservationTypeDetails": ".observation_type_details",
    "ObservatoryPolicy": ".observatory_policy",
    "ObservingBlock": ".observing_block",
    "OsdDataModel": ".osd_data_model",
    "Panel": ".panel",
    "PanelCreateRequest": ".panel_create_request",
    "PanelCreateResponse": ".panel_create_response",
    "PanelDecision": ".panel_decision",
    "PanelReview": ".panel_review",
    "PanelReviewReviewType": ".panel_review_review_type",
    "PanelReviewReviewType_ScienceReview": ".panel_review_review_type",
    "PanelReviewReviewType_TechnicalReview": ".panel_review_review_type",
    "PanelReviewStatus": ".panel_review_status",
    "PointedMosaicParameters": ".pointed_mosaic_parameters",
    "PointingCorrection": ".pointing_correction",
    "PointingKind": ".pointing_kind",
    "PointingPattern": ".pointing_pattern",
    "PointingPatternParametersItem": ".pointing_pattern_parameters_item",
    "PointingPatternParametersItem_CrossScanParameters": ".pointing_pattern_parameters_item",
    "PointingPatternParametersItem_FivePointParameters": ".pointing_pattern_parameters_item",
    "PointingPatternParametersItem_PointedMosaicParameters": ".pointing_pattern_parameters_item",
    "PointingPatternParametersItem_RasterParameters": ".pointing_pattern_parameters_item",
    "PointingPatternParametersItem_SinglePointParameters": ".pointing_pattern_parameters_item",
    "PointingPatternParametersItem_SpiralParameters": ".pointing_pattern_parameters_item",
    "PointingPatternParametersItem_StarRasterParameters": ".pointing_pattern_parameters_item",
    "PrjSbdLinkResponse": ".prj_sbd_link_response",
    "Project": ".project",
    "Proposal": ".proposal",
    "ProposalAccess": ".proposal_access",
    "ProposalAccessByProposalResponse": ".proposal_access_by_proposal_response",
    "ProposalAccessCreate": ".proposal_access_create",
    "ProposalAccessResponse": ".proposal_access_response",
    "ProposalAssignment": ".proposal_assignment",
    "ProposalCreate": ".proposal_create",
    "ProposalInfo": ".proposal_info",
    "ProposalPermissions": ".proposal_permissions",
    "ProposalProjectDetails": ".proposal_project_details",
    "ProposalReportResponse": ".proposal_report_response",
    "ProposalRole": ".proposal_role",
    "ProposalStatus": ".proposal_status",
    "PssConfiguration": ".pss_configuration",
    "PstConfiguration": ".pst_configuration",
    "PstSpwConfiguration": ".pst_spw_configuration",
    "PythonArguments": ".python_arguments",
    "Quantity": ".quantity",
    "RadialVelocity": ".radial_velocity",
    "RadialVelocityDefinition": ".radial_velocity_definition",
    "RadialVelocityQuantity": ".radial_velocity_quantity",
    "RadialVelocityQuantityUnit": ".radial_velocity_quantity_unit",
    "RadialVelocityReferenceFrame": ".radial_velocity_reference_frame",
    "RasterParameters": ".raster_parameters",
    "ReceiverBand": ".receiver_band",
    "ReceiverInformation": ".receiver_information",
    "Recommendation": ".recommendation",
    "ReferenceFrame": ".reference_frame",
    "Result": ".result",
    "ResultResult": ".result_result",
    "ResultResult_IntegrationTime": ".result_result",
    "ResultResult_Sensitivity": ".result_result",
    "ResultsType": ".results_type",
    "ReviewStatus": ".review_status",
    "ReviewerAssignment": ".reviewer_assignment",
    "ReviewerStatus": ".reviewer_status",
    "SbDefinition": ".sb_definition",
    "SbDefinitionActivitiesValue": ".sb_definition_activities_value",
    "SbDefinitionActivitiesValue_Filesystem": ".sb_definition_activities_value",
    "SbDefinitionActivitiesValue_Git": ".sb_definition_activities_value",
    "SbDefinitionActivitiesValue_Inline": ".sb_definition_activities_value",
    "ScanDefinition": ".scan_definition",
    "ScienceProgramme": ".science_programme",
    "ScienceReview": ".science_review",
    "SdpConfiguration": ".sdp_configuration",
    "SdpScript": ".sdp_script",
    "Sensitivity": ".sensitivity",
    "SinglePointParameters": ".single_point_parameters",
    "SkaOsoPdmProposalInfoProposalType": ".ska_oso_pdm_proposal_info_proposal_type",
    "SkaOsoPdmSbDefinitionCspMidcbfBand5BSubband": ".ska_oso_pdm_sb_definition_csp_midcbf_band5b_subband",
    "SkaOsoServicesCommonOsdmapperBand5BSubband": ".ska_oso_services_common_osdmapper_band5b_subband",
    "SkaOsoServicesPhtModelsSchemasProposalType": ".ska_oso_services_pht_models_schemas_proposal_type",
    "SolarSystemObjectName": ".solar_system_object_name",
    "SpecialCoordinates": ".special_coordinates",
    "SpiralParameters": ".spiral_parameters",
    "StarRasterParameters": ".star_raster_parameters",
    "SubArrayLow": ".sub_array_low",
    "Subarray": ".subarray",
    "SubarrayBeamConfiguration": ".subarray_beam_configuration",
    "SubarrayConfiguration": ".subarray_configuration",
    "SubarrayReceptorsItem": ".subarray_receptors_item",
    "Subband": ".subband",
    "Supplied": ".supplied",
    "SurfaceBrightnessSensitivity": ".surface_brightness_sensitivity",
    "SynthesizedBeamSize": ".synthesized_beam_size",
    "Target": ".target",
    "TargetReferenceCoordinate": ".target_reference_coordinate",
    "TargetReferenceCoordinate_Altaz": ".target_reference_coordinate",
    "TargetReferenceCoordinate_Galactic": ".target_reference_coordinate",
    "TargetReferenceCoordinate_Icrs": ".target_reference_coordinate",
    "TargetReferenceCoordinate_Special": ".target_reference_coordinate",
    "TechnicalReview": ".technical_review",
    "TelescopeCapabilities": ".telescope_capabilities",
    "TelescopeType": ".telescope_type",
    "TiedArrayBeams": ".tied_array_beams",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
    "ValidationResponse": ".validation_response",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "Aa2Low",
    "Aa2Mid",
    "AltAzCoordinates",
    "AngleUnits",
    "Aperture",
    "Author",
    "BasicCapabilitiesLow",
    "BasicCapabilitiesMid",
    "Beam",
    "BeamBeamCoordinate",
    "BeamBeamCoordinate_Altaz",
    "BeamBeamCoordinate_Galactic",
    "BeamBeamCoordinate_Icrs",
    "BeamBeamCoordinate_Special",
    "BodyGetProposalsBatchSkaOsoServicesOsoApiV5PhtPrslsBatchPost",
    "Capabilities",
    "ChannelAveragingFactor",
    "CommonConfiguration",
    "Configuration",
    "Conflict",
    "CoordinatesOffset",
    "Correlation",
    "CorrelationSpwConfiguration",
    "CrossScanParameters",
    "CspConfiguration",
    "CycleInformation",
    "CyclePolicies",
    "DataProductSdp",
    "DataProductSrc",
    "DishAllocation",
    "Document",
    "EmailRequest",
    "Equatorial",
    "EquatorialResponse",
    "FeasibilityStatus",
    "FilesystemScript",
    "FivePointParameters",
    "FrequencyBand",
    "Galactic",
    "GalacticCoordinates",
    "GalacticResponse",
    "GitScript",
    "HttpValidationError",
    "IcrsCoordinates",
    "Info",
    "InlineScript",
    "Integration",
    "Investigator",
    "Low",
    "LowArray",
    "LowCbfConfiguration",
    "LowConfiguration",
    "MccsAllocation",
    "Metadata",
    "Mid",
    "MidArray",
    "MidCbfConfiguration",
    "MidConfiguration",
    "ObservationSets",
    "ObservationSetsArrayDetails",
    "ObservationSetsArrayDetails_SkaLow",
    "ObservationSetsArrayDetails_SkaMid",
    "ObservationTypeDetails",
    "ObservatoryPolicy",
    "ObservingBlock",
    "OsdDataModel",
    "Panel",
    "PanelCreateRequest",
    "PanelCreateResponse",
    "PanelDecision",
    "PanelReview",
    "PanelReviewReviewType",
    "PanelReviewReviewType_ScienceReview",
    "PanelReviewReviewType_TechnicalReview",
    "PanelReviewStatus",
    "PointedMosaicParameters",
    "PointingCorrection",
    "PointingKind",
    "PointingPattern",
    "PointingPatternParametersItem",
    "PointingPatternParametersItem_CrossScanParameters",
    "PointingPatternParametersItem_FivePointParameters",
    "PointingPatternParametersItem_PointedMosaicParameters",
    "PointingPatternParametersItem_RasterParameters",
    "PointingPatternParametersItem_SinglePointParameters",
    "PointingPatternParametersItem_SpiralParameters",
    "PointingPatternParametersItem_StarRasterParameters",
    "PrjSbdLinkResponse",
    "Project",
    "Proposal",
    "ProposalAccess",
    "ProposalAccessByProposalResponse",
    "ProposalAccessCreate",
    "ProposalAccessResponse",
    "ProposalAssignment",
    "ProposalCreate",
    "ProposalInfo",
    "ProposalPermissions",
    "ProposalProjectDetails",
    "ProposalReportResponse",
    "ProposalRole",
    "ProposalStatus",
    "PssConfiguration",
    "PstConfiguration",
    "PstSpwConfiguration",
    "PythonArguments",
    "Quantity",
    "RadialVelocity",
    "RadialVelocityDefinition",
    "RadialVelocityQuantity",
    "RadialVelocityQuantityUnit",
    "RadialVelocityReferenceFrame",
    "RasterParameters",
    "ReceiverBand",
    "ReceiverInformation",
    "Recommendation",
    "ReferenceFrame",
    "Result",
    "ResultResult",
    "ResultResult_IntegrationTime",
    "ResultResult_Sensitivity",
    "ResultsType",
    "ReviewStatus",
    "ReviewerAssignment",
    "ReviewerStatus",
    "SbDefinition",
    "SbDefinitionActivitiesValue",
    "SbDefinitionActivitiesValue_Filesystem",
    "SbDefinitionActivitiesValue_Git",
    "SbDefinitionActivitiesValue_Inline",
    "ScanDefinition",
    "ScienceProgramme",
    "ScienceReview",
    "SdpConfiguration",
    "SdpScript",
    "Sensitivity",
    "SinglePointParameters",
    "SkaOsoPdmProposalInfoProposalType",
    "SkaOsoPdmSbDefinitionCspMidcbfBand5BSubband",
    "SkaOsoServicesCommonOsdmapperBand5BSubband",
    "SkaOsoServicesPhtModelsSchemasProposalType",
    "SolarSystemObjectName",
    "SpecialCoordinates",
    "SpiralParameters",
    "StarRasterParameters",
    "SubArrayLow",
    "Subarray",
    "SubarrayBeamConfiguration",
    "SubarrayConfiguration",
    "SubarrayReceptorsItem",
    "Subband",
    "Supplied",
    "SurfaceBrightnessSensitivity",
    "SynthesizedBeamSize",
    "Target",
    "TargetReferenceCoordinate",
    "TargetReferenceCoordinate_Altaz",
    "TargetReferenceCoordinate_Galactic",
    "TargetReferenceCoordinate_Icrs",
    "TargetReferenceCoordinate_Special",
    "TechnicalReview",
    "TelescopeCapabilities",
    "TelescopeType",
    "TiedArrayBeams",
    "ValidationError",
    "ValidationErrorLocItem",
    "ValidationResponse",
]

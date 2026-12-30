

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResearchScienceSearchFieldOfStudyInfoLabel(enum.StrEnum):
    """
    A label that represents the field of study.
    """

    UNKNOWN_FIELD_OF_STUDY_LABEL = "UNKNOWN_FIELD_OF_STUDY_LABEL"
    HUMANITIES = "HUMANITIES"
    SOCIAL_AND_BEHAVIOURAL_SCIENCE = "SOCIAL_AND_BEHAVIOURAL_SCIENCE"
    BIOLOGY = "BIOLOGY"
    MEDICINE = "MEDICINE"
    AGRICULTURE_FORESTRY_HORTICULTURE_AND_VETERINARY_MEDICINE = (
        "AGRICULTURE_FORESTRY_HORTICULTURE_AND_VETERINARY_MEDICINE"
    )
    CHEMISTRY = "CHEMISTRY"
    PHYSICS = "PHYSICS"
    MATHEMATICS = "MATHEMATICS"
    GEOSCIENCES_AND_GEOGRAPHY = "GEOSCIENCES_AND_GEOGRAPHY"
    MECHANICAL_AND_INDUSTRIAL_ENGINEERING = "MECHANICAL_AND_INDUSTRIAL_ENGINEERING"
    THERMAL_ENGINEERING_AND_PROCESS_ENGINEERING = "THERMAL_ENGINEERING_AND_PROCESS_ENGINEERING"
    MATERIALS_SCIENCE_AND_ENGINEERING = "MATERIALS_SCIENCE_AND_ENGINEERING"
    COMPUTER_SCIENCE_ELECTRICAL_AND_SYSTEM_ENGINEERING = "COMPUTER_SCIENCE_ELECTRICAL_AND_SYSTEM_ENGINEERING"
    CONSTRUCTION_ENGINEERING_AND_ARCHITECTURE = "CONSTRUCTION_ENGINEERING_AND_ARCHITECTURE"

    def visit(
        self,
        unknown_field_of_study_label: typing.Callable[[], T_Result],
        humanities: typing.Callable[[], T_Result],
        social_and_behavioural_science: typing.Callable[[], T_Result],
        biology: typing.Callable[[], T_Result],
        medicine: typing.Callable[[], T_Result],
        agriculture_forestry_horticulture_and_veterinary_medicine: typing.Callable[[], T_Result],
        chemistry: typing.Callable[[], T_Result],
        physics: typing.Callable[[], T_Result],
        mathematics: typing.Callable[[], T_Result],
        geosciences_and_geography: typing.Callable[[], T_Result],
        mechanical_and_industrial_engineering: typing.Callable[[], T_Result],
        thermal_engineering_and_process_engineering: typing.Callable[[], T_Result],
        materials_science_and_engineering: typing.Callable[[], T_Result],
        computer_science_electrical_and_system_engineering: typing.Callable[[], T_Result],
        construction_engineering_and_architecture: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResearchScienceSearchFieldOfStudyInfoLabel.UNKNOWN_FIELD_OF_STUDY_LABEL:
            return unknown_field_of_study_label()
        if self is ResearchScienceSearchFieldOfStudyInfoLabel.HUMANITIES:
            return humanities()
        if self is ResearchScienceSearchFieldOfStudyInfoLabel.SOCIAL_AND_BEHAVIOURAL_SCIENCE:
            return social_and_behavioural_science()
        if self is ResearchScienceSearchFieldOfStudyInfoLabel.BIOLOGY:
            return biology()
        if self is ResearchScienceSearchFieldOfStudyInfoLabel.MEDICINE:
            return medicine()
        if self is ResearchScienceSearchFieldOfStudyInfoLabel.AGRICULTURE_FORESTRY_HORTICULTURE_AND_VETERINARY_MEDICINE:
            return agriculture_forestry_horticulture_and_veterinary_medicine()
        if self is ResearchScienceSearchFieldOfStudyInfoLabel.CHEMISTRY:
            return chemistry()
        if self is ResearchScienceSearchFieldOfStudyInfoLabel.PHYSICS:
            return physics()
        if self is ResearchScienceSearchFieldOfStudyInfoLabel.MATHEMATICS:
            return mathematics()
        if self is ResearchScienceSearchFieldOfStudyInfoLabel.GEOSCIENCES_AND_GEOGRAPHY:
            return geosciences_and_geography()
        if self is ResearchScienceSearchFieldOfStudyInfoLabel.MECHANICAL_AND_INDUSTRIAL_ENGINEERING:
            return mechanical_and_industrial_engineering()
        if self is ResearchScienceSearchFieldOfStudyInfoLabel.THERMAL_ENGINEERING_AND_PROCESS_ENGINEERING:
            return thermal_engineering_and_process_engineering()
        if self is ResearchScienceSearchFieldOfStudyInfoLabel.MATERIALS_SCIENCE_AND_ENGINEERING:
            return materials_science_and_engineering()
        if self is ResearchScienceSearchFieldOfStudyInfoLabel.COMPUTER_SCIENCE_ELECTRICAL_AND_SYSTEM_ENGINEERING:
            return computer_science_electrical_and_system_engineering()
        if self is ResearchScienceSearchFieldOfStudyInfoLabel.CONSTRUCTION_ENGINEERING_AND_ARCHITECTURE:
            return construction_engineering_and_architecture()

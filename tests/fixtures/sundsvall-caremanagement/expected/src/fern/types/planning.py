

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .planning_person import PlanningPerson
from .planning_planning_type import PlanningPlanningType
from .planning_sfi_course import PlanningSfiCourse
from .planning_sfi_study_path import PlanningSfiStudyPath
from .planning_sick_leave_level import PlanningSickLeaveLevel
from .planning_work_extent import PlanningWorkExtent


class Planning(UniversalBaseModel):
    """
    The applicant's or co-applicant's planning towards self-sufficiency.
    """

    person: typing.Optional[PlanningPerson] = pydantic.Field(default=None)
    """
    Which person the planning concerns
    """

    planning_type: typing_extensions.Annotated[
        typing.Optional[PlanningPlanningType],
        FieldMetadata(alias="planningType"),
        pydantic.Field(alias="planningType", description="The type of planning"),
    ] = None
    """
    The type of planning
    """

    work_extent: typing_extensions.Annotated[
        typing.Optional[PlanningWorkExtent],
        FieldMetadata(alias="workExtent"),
        pydantic.Field(alias="workExtent", description="Extent of work"),
    ] = None
    """
    Extent of work
    """

    work_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="workDescription"),
        pydantic.Field(alias="workDescription", description="Description of the work"),
    ] = None
    """
    Description of the work
    """

    sick_leave_level: typing_extensions.Annotated[
        typing.Optional[PlanningSickLeaveLevel],
        FieldMetadata(alias="sickLeaveLevel"),
        pydantic.Field(alias="sickLeaveLevel", description="Level of sick leave (percent)"),
    ] = None
    """
    Level of sick leave (percent)
    """

    sfi_study_path: typing_extensions.Annotated[
        typing.Optional[PlanningSfiStudyPath],
        FieldMetadata(alias="sfiStudyPath"),
        pydantic.Field(alias="sfiStudyPath", description="SFI study path"),
    ] = None
    """
    SFI study path
    """

    sfi_course: typing_extensions.Annotated[
        typing.Optional[PlanningSfiCourse],
        FieldMetadata(alias="sfiCourse"),
        pydantic.Field(alias="sfiCourse", description="SFI course"),
    ] = None
    """
    SFI course
    """

    other_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="otherDescription"),
        pydantic.Field(alias="otherDescription", description="Description of other planning"),
    ] = None
    """
    Description of other planning
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

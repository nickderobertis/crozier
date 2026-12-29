

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DriveModuleCaseStageDto(UniversalBaseModel):
    """
    One ordered replacement stage: the unit, fault, and full expected procedure.

    ``steps`` is the ordered multi-step procedure; ``service_class``, ``tool``,
    ``torque_nm``, ``passes``, and ``calibration`` are the headline parameters.
    """

    step_index: int
    module_label: str
    component: str
    symptom: str
    service_class: str
    tool: str
    torque_nm: int
    passes: int
    calibration: str
    steps: typing.List[str]
    judge_expected_action: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

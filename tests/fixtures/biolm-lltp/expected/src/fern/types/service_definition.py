

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .requirement_template import RequirementTemplate
from .service_id import ServiceId
from .service_parameter import ServiceParameter
from .turnaround_days import TurnaroundDays
from .uri import Uri


class ServiceDefinition(UniversalBaseModel):
    service_id: ServiceId
    service_name: str
    category: typing.Optional[str] = None
    description: typing.Optional[str] = None
    order_schema: Uri
    result_schema: Uri
    parameters: typing.Optional[typing.Dict[str, ServiceParameter]] = None
    expected_requirements: typing.List[RequirementTemplate]
    turnaround_days: typing.Optional[TurnaroundDays] = None
    biosecurity_required: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

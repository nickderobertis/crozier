

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assigned_to import AssignedTo
from .relay_hint import RelayHint
from .requirement_id import RequirementId
from .requirement_type import RequirementType
from .uri import Uri


class RequirementTemplate(UniversalBaseModel):
    requirement_id: RequirementId
    label: typing.Optional[str] = None
    type: RequirementType
    assigned_to: AssignedTo
    depends_on: typing.Optional[typing.List[RequirementId]] = None
    typical_wait_hours: typing.Optional[int] = pydantic.Field(default=None)
    """
    Typical wait time in hours
    """

    input_schema: typing.Optional[Uri] = None
    relay: typing.Optional[RelayHint] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

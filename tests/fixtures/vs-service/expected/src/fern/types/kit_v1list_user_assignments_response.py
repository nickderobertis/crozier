

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .kit_v1assignment import KitV1Assignment


class KitV1ListUserAssignmentsResponse(UniversalBaseModel):
    """
    Response containing user assignments list
    """

    assignments: typing.Optional[typing.List[KitV1Assignment]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

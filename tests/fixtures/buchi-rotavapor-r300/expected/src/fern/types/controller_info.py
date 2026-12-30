

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .controller_info_run_counters import ControllerInfoRunCounters
from .sub_component_info import SubComponentInfo


class ControllerInfo(SubComponentInfo):
    """
    Controller/Interface info
    """

    run_counters: typing_extensions.Annotated[
        ControllerInfoRunCounters,
        FieldMetadata(alias="runCounters"),
        pydantic.Field(alias="runCounters", description="Number of starts per mode."),
    ]
    """
    Number of starts per mode.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

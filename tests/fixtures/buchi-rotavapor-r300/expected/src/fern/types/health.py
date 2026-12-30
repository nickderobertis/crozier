

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .health_leak_tests_item import HealthLeakTestsItem


class Health(UniversalBaseModel):
    """
    Health test results.
    """

    leak_tests: typing_extensions.Annotated[
        typing.Optional[typing.List[HealthLeakTestsItem]],
        FieldMetadata(alias="leakTests"),
        pydantic.Field(alias="leakTests", description="Recent leak tests."),
    ] = None
    """
    Recent leak tests.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

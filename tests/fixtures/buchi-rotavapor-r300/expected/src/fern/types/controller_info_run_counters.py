

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ControllerInfoRunCounters(UniversalBaseModel):
    """
    Number of starts per mode.
    """

    total_runs: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalRuns"),
        pydantic.Field(alias="totalRuns", description="Total number of starts."),
    ] = None
    """
    Total number of starts.
    """

    manual: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of starts in manual mode.
    """

    timer: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of starts in timer mode.
    """

    continuous: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of starts in continuous mode.
    """

    solvent: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of starts using the solvent library.
    """

    method: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of starts using a method.
    """

    auto_dest: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="autoDest"),
        pydantic.Field(alias="autoDest", description="Number of starts in AutoDest mode."),
    ] = None
    """
    Number of starts in AutoDest mode.
    """

    cloud_dest: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="cloudDest"),
        pydantic.Field(alias="cloudDest", description="Number of starts using CloudDest mode."),
    ] = None
    """
    Number of starts using CloudDest mode.
    """

    drying: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of starts using Drying mode.
    """

    leak_test: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="leakTest"),
        pydantic.Field(alias="leakTest", description="Number of leak tests."),
    ] = None
    """
    Number of leak tests.
    """

    calibration: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of calibration runs.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

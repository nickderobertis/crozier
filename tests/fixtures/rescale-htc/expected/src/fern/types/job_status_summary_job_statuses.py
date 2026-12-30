

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class JobStatusSummaryJobStatuses(UniversalBaseModel):
    submitted_to_rescale: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="SUBMITTED_TO_RESCALE"), pydantic.Field(alias="SUBMITTED_TO_RESCALE")
    ] = None
    submitted_to_provider: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="SUBMITTED_TO_PROVIDER"),
        pydantic.Field(alias="SUBMITTED_TO_PROVIDER"),
    ] = None
    runnable: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="RUNNABLE"), pydantic.Field(alias="RUNNABLE")
    ] = None
    starting: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="STARTING"), pydantic.Field(alias="STARTING")
    ] = None
    running: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="RUNNING"), pydantic.Field(alias="RUNNING")
    ] = None
    succeeded: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="SUCCEEDED"), pydantic.Field(alias="SUCCEEDED")
    ] = None
    failed: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="FAILED"), pydantic.Field(alias="FAILED")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

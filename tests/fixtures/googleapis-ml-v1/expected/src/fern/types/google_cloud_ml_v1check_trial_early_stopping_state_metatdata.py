

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudMlV1CheckTrialEarlyStoppingStateMetatdata(UniversalBaseModel):
    """
    This message will be placed in the metadata field of a google.longrunning.Operation associated with a CheckTrialEarlyStoppingState request.
    """

    create_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createTime"),
        pydantic.Field(alias="createTime", description="The time at which the operation was submitted."),
    ] = None
    """
    The time at which the operation was submitted.
    """

    study: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the study that the trial belongs to.
    """

    trial: typing.Optional[str] = pydantic.Field(default=None)
    """
    The trial name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dfsp_state_status_enum import DfspStateStatusEnum


class DfspStateStatus(UniversalBaseModel):
    status: DfspStateStatusEnum
    state_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stateDescription"),
        pydantic.Field(alias="stateDescription", description="Describes the current state."),
    ] = None
    """
    Describes the current state.
    """

    error_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errorDescription"),
        pydantic.Field(alias="errorDescription", description="Provides details in case of an error."),
    ] = None
    """
    Provides details in case of an error.
    """

    last_updated: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="lastUpdated"),
        pydantic.Field(alias="lastUpdated", description="The date and time when the state was last updated."),
    ]
    """
    The date and time when the state was last updated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

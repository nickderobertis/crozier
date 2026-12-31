

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dfsp_state_status_enum import DfspStateStatusEnum
from .dfsp_states_status_array_item_state import DfspStatesStatusArrayItemState


class DfspStatesStatusArrayItem(UniversalBaseModel):
    state: DfspStatesStatusArrayItemState = pydantic.Field()
    """
    The state identifier
    """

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
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastUpdated"),
        pydantic.Field(alias="lastUpdated", description="The date and time when the state was last updated"),
    ] = None
    """
    The date and time when the state was last updated
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

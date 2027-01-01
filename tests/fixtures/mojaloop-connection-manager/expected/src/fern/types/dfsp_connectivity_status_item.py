

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dfsp_connectivity_status_item_ping_status import DfspConnectivityStatusItemPingStatus
from .dfsp_states_status_array import DfspStatesStatusArray


class DfspConnectivityStatusItem(UniversalBaseModel):
    dfsp_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="dfspId"), pydantic.Field(alias="dfspId", description="The DFSP identifier")
    ]
    """
    The DFSP identifier
    """

    ping_status: typing_extensions.Annotated[
        typing.Optional[DfspConnectivityStatusItemPingStatus],
        FieldMetadata(alias="pingStatus"),
        pydantic.Field(alias="pingStatus", description="Current ping status of the DFSP"),
    ] = None
    """
    Current ping status of the DFSP
    """

    last_updated_ping_status_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastUpdatedPingStatusAt"),
        pydantic.Field(
            alias="lastUpdatedPingStatusAt", description="The date and time when the ping status was last updated"
        ),
    ] = None
    """
    The date and time when the ping status was last updated
    """

    states_status: typing_extensions.Annotated[
        typing.Optional[DfspStatesStatusArray],
        FieldMetadata(alias="statesStatus"),
        pydantic.Field(alias="statesStatus", description="Current state status information for the DFSP"),
    ] = None
    """
    Current state status information for the DFSP
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

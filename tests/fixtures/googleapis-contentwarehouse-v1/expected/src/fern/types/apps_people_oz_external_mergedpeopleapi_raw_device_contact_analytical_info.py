

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_sync_info import SocialGraphApiProtoSyncInfo


class AppsPeopleOzExternalMergedpeopleapiRawDeviceContactAnalyticalInfo(UniversalBaseModel):
    data_set: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dataSet"),
        pydantic.Field(
            alias="dataSet", description="The data set within the account that this raw contact belongs to."
        ),
    ] = None
    """
    The data set within the account that this raw contact belongs to.
    """

    dirty: typing.Optional[bool] = pydantic.Field(default=None)
    """
    The CP2 dirty field which indicates the sync state of the raw contact: https://developer.android.com/reference/android/provider/ContactsContract.SyncColumns#DIRTY True if the row is changed but not synced
    """

    source_id_exist: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="sourceIdExist"),
        pydantic.Field(
            alias="sourceIdExist",
            description="Whether the source ID exists for non-Google contacts. Won't set for Google contacts.",
        ),
    ] = None
    """
    Whether the source ID exists for non-Google contacts. Won't set for Google contacts.
    """

    sync_info: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoSyncInfo],
        FieldMetadata(alias="syncInfo"),
        pydantic.Field(alias="syncInfo", description="The Sync Info of a raw contact."),
    ] = None
    """
    The Sync Info of a raw contact.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

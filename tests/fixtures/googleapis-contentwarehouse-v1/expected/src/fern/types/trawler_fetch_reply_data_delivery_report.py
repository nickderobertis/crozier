

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .trawler_event import TrawlerEvent
from .trawler_fetch_reply_data_delivery_report_status import TrawlerFetchReplyDataDeliveryReportStatus


class TrawlerFetchReplyDataDeliveryReport(UniversalBaseModel):
    """
    Depending on which Data Acquisition API the client uses, the fetched content can be delivered to the client in the RPC, via Goops, or copied to the client's storage system (possibly after transformation). In the latter case, DeliveryReport will contain info about the delivery status, such as whether we have permission error, whether the destination storage is out of quota, etc).
    """

    events: typing.Optional[typing.List[TrawlerEvent]] = pydantic.Field(default=None)
    """
    The events store the detail of messages (usually error).
    """

    file_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="filePath"),
        pydantic.Field(
            alias="filePath",
            description="The complete path (include the file name) of the file downloaded. For requests that require delivery, this path will be the user specified location. For requests that use Multiverse default storage, this path will be the managed by Multiverse.",
        ),
    ] = None
    """
    The complete path (include the file name) of the file downloaded. For requests that require delivery, this path will be the user specified location. For requests that use Multiverse default storage, this path will be the managed by Multiverse.
    """

    status: typing.Optional[TrawlerFetchReplyDataDeliveryReportStatus] = pydantic.Field(default=None)
    """
    Status of the transfer action.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

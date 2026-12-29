

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .webhook_event import WebhookEvent
from .webhook_verb import WebhookVerb


class Webhook(UniversalBaseModel):
    """
    Webhook example
    ```
     {
       "name": "WebHookTestRun",
       "url": "https://hookb.in/6J6aD2ngoOh2Z20mYjpq",
       "payloadTemplate": "
       {
         'Me' : 'I am RunEvent','Status' : '${NewStat}',
         'OldSts' : '${OldStat}', 'SN': '${SerialNo}',
         'IN': '${SysName}',
         'RID': '${RunId}',
         'RT': '${ProcessTime}',
         'AT': '${TimeStamp}'
       }",
       "disableCertCheck": true,
       "event": "RunStat_Run",
       "verb": "GET",
       "additionalHeaders": {}
     }
     ```
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the webhook subscription.
    """

    event: WebhookEvent = pydantic.Field()
    """
    Name of the event that will trigger this webhook.
    """

    url: str = pydantic.Field()
    """
    The target URL invoked when the event occurs.
    """

    verb: typing.Optional[WebhookVerb] = pydantic.Field(default=None)
    """
    The HTTP verb to be used when invoking the target URL.
    """

    payload_template: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="payloadTemplate"),
        pydantic.Field(
            alias="payloadTemplate",
            description="The template of the payload to be sent to the webhook target. It can contain placeholders. `\"{'SN=','${SerialNo}'}\"`. There are generic placeholders that are always available as well as other that are specific to the event.\n\nGeneric Placeholders:\n  - SerialNo\n  - SysName\n  - TimeStamp\n  - ProcessTime\n  - RunId\n\nRunStat_all:\n  - OldStat\n  - NewStat\n  \nMsg_All:\n  - MsgNo\n  - MsgTxtEn\n  - Level",
        ),
    ] = None
    """
    The template of the payload to be sent to the webhook target. It can contain placeholders. `"{'SN=','${SerialNo}'}"`. There are generic placeholders that are always available as well as other that are specific to the event.
    
    Generic Placeholders:
      - SerialNo
      - SysName
      - TimeStamp
      - ProcessTime
      - RunId
    
    RunStat_all:
      - OldStat
      - NewStat
      
    Msg_All:
      - MsgNo
      - MsgTxtEn
      - Level
    """

    additional_headers: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]],
        FieldMetadata(alias="additionalHeaders"),
        pydantic.Field(
            alias="additionalHeaders",
            description="List of headers. Header values are not allowed to contain placeholders",
        ),
    ] = None
    """
    List of headers. Header values are not allowed to contain placeholders
    """

    disable_cert_check: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="disableCertCheck"),
        pydantic.Field(
            alias="disableCertCheck",
            description="Skip the TLS certificate valudation. Set this to true if your target server uses a self-signed certificate or if there is no internet connectivity. if there is no Internet connectivity,  webhook does not work.",
        ),
    ] = None
    """
    Skip the TLS certificate valudation. Set this to true if your target server uses a self-signed certificate or if there is no internet connectivity. if there is no Internet connectivity,  webhook does not work.
    """

    number_of_calls: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numberOfCalls"),
        pydantic.Field(
            alias="numberOfCalls", description="Number of calls that were made to the target url since registration."
        ),
    ] = None
    """
    Number of calls that were made to the target url since registration.
    """

    number_of_errors: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numberOfErrors"),
        pydantic.Field(
            alias="numberOfErrors", description="Number of unsucessful calls to the target url since registration."
        ),
    ] = None
    """
    Number of unsucessful calls to the target url since registration.
    """

    last_error: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastError"),
        pydantic.Field(alias="lastError", description="Most recent error since system start"),
    ] = None
    """
    Most recent error since system start
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

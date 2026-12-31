

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WebhookSubscription(UniversalBaseModel):
    api_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="apiId"), pydantic.Field(alias="apiId")
    ] = None
    app_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="appId"), pydantic.Field(alias="appId")
    ] = None
    topic: typing.Optional[str] = None
    call_back_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="callBackUrl"), pydantic.Field(alias="callBackUrl")
    ] = None
    delivery_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="deliveryTime"), pydantic.Field(alias="deliveryTime")
    ] = None
    delivery_status: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="deliveryStatus"), pydantic.Field(alias="deliveryStatus")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

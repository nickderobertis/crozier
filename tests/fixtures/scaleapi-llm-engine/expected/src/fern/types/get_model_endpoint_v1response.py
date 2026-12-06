

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .callback_auth import CallbackAuth
from .model_endpoint_deployment_state import ModelEndpointDeploymentState
from .model_endpoint_resource_state import ModelEndpointResourceState
from .model_endpoint_status import ModelEndpointStatus
from .model_endpoint_type import ModelEndpointType


class GetModelEndpointV1Response(UniversalBaseModel):
    id: str
    name: str
    endpoint_type: ModelEndpointType
    destination: str
    deployment_name: typing.Optional[str] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    bundle_name: str
    status: ModelEndpointStatus
    post_inference_hooks: typing.Optional[typing.List[str]] = None
    default_callback_url: typing.Optional[str] = None
    default_callback_auth: typing.Optional[CallbackAuth] = None
    labels: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    aws_role: typing.Optional[str] = None
    results_s3bucket: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="results_s3_bucket"), pydantic.Field(alias="results_s3_bucket")
    ] = None
    created_by: str
    created_at: dt.datetime
    last_updated_at: dt.datetime
    deployment_state: typing.Optional[ModelEndpointDeploymentState] = None
    resource_state: typing.Optional[ModelEndpointResourceState] = None
    num_queued_items: typing.Optional[int] = None
    public_inference: typing.Optional[bool] = None
    task_expires_seconds: typing.Optional[int] = None
    queue_message_timeout_seconds: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

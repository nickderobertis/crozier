

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1config import GoogleCloudMlV1Config


class GoogleCloudMlV1GetConfigResponse(UniversalBaseModel):
    """
    Returns service account information associated with a project.
    """

    config: typing.Optional[GoogleCloudMlV1Config] = None
    service_account: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serviceAccount"),
        pydantic.Field(
            alias="serviceAccount", description="The service account Cloud ML uses to access resources in the project."
        ),
    ] = None
    """
    The service account Cloud ML uses to access resources in the project.
    """

    service_account_project: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serviceAccountProject"),
        pydantic.Field(alias="serviceAccountProject", description="The project number for `service_account`."),
    ] = None
    """
    The project number for `service_account`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

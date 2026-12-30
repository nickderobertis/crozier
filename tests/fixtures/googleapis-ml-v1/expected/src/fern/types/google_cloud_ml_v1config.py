

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudMlV1Config(UniversalBaseModel):
    tpu_service_account: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tpuServiceAccount"),
        pydantic.Field(alias="tpuServiceAccount", description="The service account Cloud ML uses to run on TPU node."),
    ] = None
    """
    The service account Cloud ML uses to run on TPU node.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

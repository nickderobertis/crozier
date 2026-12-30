

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .pair_status import PairStatus


class PairPollResponse(UniversalBaseModel):
    status: PairStatus
    device_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceToken"),
        pydantic.Field(alias="deviceToken", description="Present only when `status` is `approved`."),
    ] = None
    """
    Present only when `status` is `approved`.
    """

    user_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="userId"),
        pydantic.Field(alias="userId", description="Present only when `status` is `approved`."),
    ] = None
    """
    Present only when `status` is `approved`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

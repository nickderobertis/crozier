

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .json import Json
from .update_managed_did_service_action_type import UpdateManagedDidServiceActionType


class UpdateManagedDidServiceAction(UniversalBaseModel):
    """
    A patch to existing Service. 'type' and 'serviceEndpoint' cannot both be empty.
    """

    id: str = pydantic.Field()
    """
    The id of the service to update
    """

    type: typing.Optional[UpdateManagedDidServiceActionType] = None
    service_endpoint: typing_extensions.Annotated[
        typing.Optional[Json], FieldMetadata(alias="serviceEndpoint"), pydantic.Field(alias="serviceEndpoint")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

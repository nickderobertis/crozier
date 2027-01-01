

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .uid import Uid


class NetworkRef(UniversalBaseModel):
    """
    Reference to the network that an asset can be found on.
    The asset in question and the network must belong to the same organization.
    Deprecating.
    """

    network_uid: typing_extensions.Annotated[
        typing.Optional[Uid], FieldMetadata(alias="networkUid"), pydantic.Field(alias="networkUid")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .namespace import Namespace


class FeatureProperties(UniversalBaseModel):
    """
    The properties of the feature.
    """

    ns_com_here_xyz: typing_extensions.Annotated[
        typing.Optional[Namespace], FieldMetadata(alias="@ns:com:here:xyz"), pydantic.Field(alias="@ns:com:here:xyz")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

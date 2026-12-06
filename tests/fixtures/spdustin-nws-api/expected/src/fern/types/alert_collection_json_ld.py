

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .alert import Alert
from .alert_collection import AlertCollection
from .json_ld_context import JsonLdContext


class AlertCollectionJsonLd(AlertCollection):
    context: typing_extensions.Annotated[
        typing.Optional[JsonLdContext], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ] = None
    graph: typing_extensions.Annotated[
        typing.Optional[typing.List[Alert]], FieldMetadata(alias="@graph"), pydantic.Field(alias="@graph")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

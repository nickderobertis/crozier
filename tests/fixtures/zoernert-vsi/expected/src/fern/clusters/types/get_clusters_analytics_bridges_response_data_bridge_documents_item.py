

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetClustersAnalyticsBridgesResponseDataBridgeDocumentsItem(UniversalBaseModel):
    source_document: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="sourceDocument"),
        pydantic.Field(alias="sourceDocument"),
    ] = None
    target_document: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="targetDocument"),
        pydantic.Field(alias="targetDocument"),
    ] = None
    bridge_strength: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="bridgeStrength"), pydantic.Field(alias="bridgeStrength")
    ] = None
    bridge_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bridgeType"), pydantic.Field(alias="bridgeType")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class PostClustersRebalanceResponseData(UniversalBaseModel):
    dry_run: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="dryRun"), pydantic.Field(alias="dryRun")
    ] = None
    analysis: typing.Optional[typing.Dict[str, typing.Any]] = None
    changes: typing.Optional[typing.List[typing.Any]] = None
    summary: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ToolBarPerDocData(UniversalBaseModel):
    """
    DO NOT USE THIS FOR ANYTHING LIVE WITHOUT PERMISSION! If you want to use this for anything user-facing file a logs-access ticket describing what you want to do. This data is currently only available in the freshdocs pipeline, so it will only be present in instant mustang and certain librarian shards. Email freshdocs-indexing with questions.
    """

    visitors_past_day: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="VisitorsPastDay"),
        pydantic.Field(
            alias="VisitorsPastDay",
            description="Indicates how many distinct toolbar visitors this page had in the past day. Will only be present if the number is reasonably large.",
        ),
    ] = None
    """
    Indicates how many distinct toolbar visitors this page had in the past day. Will only be present if the number is reasonably large.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .bluray_release_candidate import BlurayReleaseCandidate


class BlurayMetadata(UniversalBaseModel):
    auto_selected: typing_extensions.Annotated[
        bool, FieldMetadata(alias="AutoSelected"), pydantic.Field(alias="AutoSelected")
    ]
    best_score: typing_extensions.Annotated[float, FieldMetadata(alias="BestScore"), pydantic.Field(alias="BestScore")]
    candidates: typing_extensions.Annotated[
        typing.List[BlurayReleaseCandidate], FieldMetadata(alias="Candidates"), pydantic.Field(alias="Candidates")
    ]
    imdbid: typing_extensions.Annotated[int, FieldMetadata(alias="IMDBID"), pydantic.Field(alias="IMDBID")]
    search_url: typing_extensions.Annotated[str, FieldMetadata(alias="SearchURL"), pydantic.Field(alias="SearchURL")]
    selected_release_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="SelectedReleaseID"), pydantic.Field(alias="SelectedReleaseID")
    ]
    selected_url: typing_extensions.Annotated[
        str, FieldMetadata(alias="SelectedURL"), pydantic.Field(alias="SelectedURL")
    ]
    selection_reason: typing_extensions.Annotated[
        str, FieldMetadata(alias="SelectionReason"), pydantic.Field(alias="SelectionReason")
    ]
    source_path: typing_extensions.Annotated[str, FieldMetadata(alias="SourcePath"), pydantic.Field(alias="SourcePath")]
    threshold: typing_extensions.Annotated[float, FieldMetadata(alias="Threshold"), pydantic.Field(alias="Threshold")]
    updated_at: typing_extensions.Annotated[str, FieldMetadata(alias="UpdatedAt"), pydantic.Field(alias="UpdatedAt")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

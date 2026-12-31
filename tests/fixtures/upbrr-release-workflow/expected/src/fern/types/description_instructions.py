

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .client_overrides import ClientOverrides
from .description_override_input import DescriptionOverrideInput
from .image_host_overrides import ImageHostOverrides
from .torrent_overrides import TorrentOverrides
from .tracker_config_overrides import TrackerConfigOverrides
from .tracker_site_overrides import TrackerSiteOverrides
from .upload_options import UploadOptions


class DescriptionInstructions(UniversalBaseModel):
    client: typing.Optional[ClientOverrides] = None
    image_host: typing_extensions.Annotated[
        ImageHostOverrides, FieldMetadata(alias="imageHost"), pydantic.Field(alias="imageHost")
    ]
    options: UploadOptions
    overrides: typing.Optional[typing.List[DescriptionOverrideInput]] = None
    questionnaire_answers: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Dict[str, str]]],
        FieldMetadata(alias="questionnaireAnswers"),
        pydantic.Field(alias="questionnaireAnswers"),
    ] = None
    template_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="templateVersion"), pydantic.Field(alias="templateVersion")
    ] = None
    torrent: typing.Optional[TorrentOverrides] = None
    tracker_config: typing_extensions.Annotated[
        typing.Optional[TrackerConfigOverrides],
        FieldMetadata(alias="trackerConfig"),
        pydantic.Field(alias="trackerConfig"),
    ] = None
    tracker_site: typing_extensions.Annotated[
        typing.Optional[TrackerSiteOverrides], FieldMetadata(alias="trackerSite"), pydantic.Field(alias="trackerSite")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

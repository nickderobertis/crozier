

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tracker_config_overrides import TrackerConfigOverrides
from .tracker_site_overrides import TrackerSiteOverrides
from .workflow_fingerprint import WorkflowFingerprint


class TrackerProjectionInstructions(UniversalBaseModel):
    additional_names: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Optional[str]]],
        FieldMetadata(alias="additionalNames"),
        pydantic.Field(alias="additionalNames"),
    ] = None
    confirmed_name_fingerprint: typing_extensions.Annotated[
        typing.Optional[WorkflowFingerprint],
        FieldMetadata(alias="confirmedNameFingerprint"),
        pydantic.Field(alias="confirmedNameFingerprint"),
    ] = None
    questionnaire: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    screenshot_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="screenshotCount"), pydantic.Field(alias="screenshotCount")
    ] = None
    tracker_config: typing_extensions.Annotated[
        typing.Optional[TrackerConfigOverrides],
        FieldMetadata(alias="trackerConfig"),
        pydantic.Field(alias="trackerConfig"),
    ] = None
    tracker_site: typing_extensions.Annotated[
        typing.Optional[TrackerSiteOverrides], FieldMetadata(alias="trackerSite"), pydantic.Field(alias="trackerSite")
    ] = None
    upload_release_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uploadReleaseName"), pydantic.Field(alias="uploadReleaseName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

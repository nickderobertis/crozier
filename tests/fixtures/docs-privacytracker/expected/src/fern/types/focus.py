

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .focus_audience import FocusAudience
from .focus_workflow import FocusWorkflow


class Focus(UniversalBaseModel):
    """
    Audience + goal booleans, flat — the goals are top-level fields, not a
    nested object. `monitor` and `cleanup` were formerly `understand` and
    `declutter`; the boot migration re-keys stored rows.
    """

    audience: FocusAudience
    monitor: typing.Optional[bool] = None
    cleanup: typing.Optional[bool] = None
    minimal: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Mutually exclusive with `monitor` and `cleanup`.
    """

    accessibility: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Modifier — combines with any primary goal.
    """

    workflow: typing.Optional[FocusWorkflow] = pydantic.Field(default=None)
    """
    Inferred from audience + goals when omitted on write, collapsing to
    `custom` where the answer is ambiguous. `other_handoff` is what
    unlocks audit-bundle export.
    """

    child_age_band: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="childAgeBand"),
        pydantic.Field(alias="childAgeBand", description="Guardian-only age band. Empty string or null clears it."),
    ] = None
    """
    Guardian-only age band. Empty string or null clears it.
    """

    ai_configured: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="aiConfigured"),
        pydantic.Field(alias="aiConfigured", description="Derived from `ai_provider`. Read-only."),
    ] = None
    """
    Derived from `ai_provider`. Read-only.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

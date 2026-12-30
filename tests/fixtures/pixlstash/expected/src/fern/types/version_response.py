

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VersionResponse(UniversalBaseModel):
    """
    Body of ``GET /version``.

    Public, unauthenticated endpoint used by the SPA for version display and by
    the daily active-install telemetry ping. ``extra="allow"`` keeps the
    response forward-compatible: new diagnostic fields can be added without
    breaking older clients that ignore unknown keys.
    """

    message: str = pydantic.Field()
    """
    Human-readable identifier for the API. Constant string.
    """

    version: str = pydantic.Field()
    """
    Running PixlStash version, read from the installed package metadata (the `version` in `pyproject.toml`).
    """

    install_type: str = pydantic.Field()
    """
    How this server was installed, for active-install telemetry. Always exactly one of: `docker` (the reliable signal — set via the `PIXLSTASH_IN_DOCKER=1` env flag or the presence of `/.dockerenv`), `pip` (the default for a plain Python/pip install), or `other` (the uncertain fallback — e.g. an installer such as the Windows Inno Setup build that declares `PIXLSTASH_INSTALL_TYPE=other`). Clients should treat any unrecognised value as `other`.
    """

    docker_variant: str = pydantic.Field()
    """
    Which Docker image variant is running, reported from the `PIXLSTASH_DOCKER_VARIANT` env var. Only meaningful when `install_type` is `docker`; defaults to `gpu` otherwise.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

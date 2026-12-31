

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class InstallBlueprintV3RequestSessionCredentials(UniversalBaseModel):
    """
    Lets the install refresh the caller's session on its own, so a run that
    outlives the ~60 minute token lifetime continues without the user present.
    Held server-side for the job's lifetime, referenced from the state machine
    rather than embedded in it, and deleted when the job finishes.

    Optional. Without it an install that outruns its token pauses at
    `status: "REAUTH_REQUIRED"` and waits to be resumed through
    `POST /v2/blueprint-manifest/jobs/{job_id}:continue`.

    Bounded by the refresh token itself (18 hours), not unlimited.
    """

    refresh_token: str = pydantic.Field()
    """
    Cognito refresh token for the caller, scoped to the source org.
    """

    client_id: str = pydantic.Field()
    """
    The Cognito app client the refresh token was issued for. Required because
    epilot provisions one user pool and app client per organization at
    runtime, so the service cannot derive it.
    """

    pipeline_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Cross-org installs only. The destination credential is not a Cognito
    session — it is minted from the refreshed source session through
    sandbox-api, so it is re-derived per continuation instead of stored.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

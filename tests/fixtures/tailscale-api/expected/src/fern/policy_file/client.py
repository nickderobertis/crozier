

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawPolicyFileClient, RawPolicyFileClient
from .types.preview_rule_matches_request_type import PreviewRuleMatchesRequestType
from .types.preview_rule_matches_response import PreviewRuleMatchesResponse
from .types.validate_and_test_policy_file_request_body import ValidateAndTestPolicyFileRequestBody
from .types.validate_and_test_policy_file_response import ValidateAndTestPolicyFileResponse


OMIT = typing.cast(typing.Any, ...)


class PolicyFileClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPolicyFileClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPolicyFileClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPolicyFileClient
        """
        return self._raw_client

    def get_policy_file(
        self,
        tailnet: str,
        *,
        details: typing.Optional[bool] = None,
        accept: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieves the current policy file for the given tailnet;
        this includes the ACL along with the rules and tests that have been defined.

        This method can return the policy file as JSON or HuJSON, depending on the Accept header.
        The response also includes an `ETag` header, which can be optionally included when [setting the policy file](#tag/policyfile/post/tailnet/{tailnet}/acl) to avoid missed updates.

        Learn more about [policy file ACL syntax](https://tailscale.com/kb/1337/acl-syntax).

        OAuth Scope: `policy_file:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        details : typing.Optional[bool]
            Request a detailed description of the tailnet policy file by providing `details=true` in the URL query string.
            Supplying any other value for `details`, or not sending the param, is treated as sending `details=false`.
            If using this, do not supply an `Accept` parameter in the header.

            The response will contain a JSON object with the fields:
            - `acl`: a base64-encoded string representation of the huJSON format.
            - `warnings`: array of strings for syntactically valid but nonsensical entries.
            - `errors`: an array of strings for parsing failures.

        accept : typing.Optional[str]
            Response is encoded as JSON if `application/json` is requested, otherwise HuJSON will be returned.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.policy_file.get_policy_file(
            tailnet="example.com",
        )
        """
        _response = self._raw_client.get_policy_file(
            tailnet, details=details, accept=accept, request_options=request_options
        )
        return _response.data

    def set_policy_file(
        self,
        tailnet: str,
        *,
        request: typing.Dict[str, typing.Any],
        accept: typing.Optional[str] = None,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Sets the ACL for the given tailnet. HuJSON and JSON are both accepted inputs.
        An `If-Match` header can be set to avoid missed updates.

        On success, returns the updated ACL in JSON or HuJSON according to the `Accept` header.
        Otherwise, errors are returned for incorrectly defined ACLs, ACLs with failing tests on attempted updates, and mismatched `If-Match` header and `ETag`.

        Learn more about [policy file ACL syntax](https://tailscale.com/kb/1337/acl-syntax).

        OAuth Scope: `policy_file`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        request : typing.Dict[str, typing.Any]

        accept : typing.Optional[str]
            Response is encoded as JSON if `application/json` is requested, otherwise HuJSON will be returned.

        if_match : typing.Optional[str]
            This is a safety mechanism to avoid overwriting other users' updates to the tailnet policy file.

            - Set the `If-Match` value to that of the `ETag` header returned in a `GET` request to `/api/v2/tailnet/{tailnet}/acl`.
              Tailscale compares the `ETag` value in your request to that of the current tailnet file and only replaces the file if there's a match.
              (A mismatch indicates that another update has been made to the file.) For example: `-H "If-Match: \\"e0b2816b418\\""`.
            - Alternately, set the `If-Match` value to `ts-default` to ensure that the policy file is replaced *only if the current policy file is still the untouched default created automatically* for each tailnet.
              For example: `-H "If-Match: \\"ts-default\\""`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.policy_file.set_policy_file(
            tailnet="example.com",
            request={
                "acls": [{"action": "accept", "ports": ["*:*"], "users": ["*"]}],
                "groups": {"group:example": ["user1@example.com", "user2@example.com"]},
                "hosts": {"example-host-1": "100.100.100.100"},
            },
        )
        """
        _response = self._raw_client.set_policy_file(
            tailnet, request=request, accept=accept, if_match=if_match, request_options=request_options
        )
        return _response.data

    def preview_rule_matches(
        self,
        tailnet: str,
        *,
        type: PreviewRuleMatchesRequestType,
        preview_for: str,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PreviewRuleMatchesResponse:
        """
        When given a user or IP port to match against,
        returns the tailnet policy rules that apply to that resource,
        without saving the policy file to the server.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        type : PreviewRuleMatchesRequestType
            Specify for which type of resource (user or IP port) matching rules are to be fetched.
            Read about [previewing changes in the admin console](https://tailscale.com/kb/1018/#previewing-changes).

            OAuth Scope: `policy_file:read`.

        preview_for : str
            - If `type` is `user`, provide the email of a valid user with registered machines.
            - If `type` is `ipport`, provide an IP address + port: `10.0.0.1:80`.

            The supplied policy file is queried with this parameter to determine which rules match.

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreviewRuleMatchesResponse
            The list of rules that apply to the resource.

        Examples
        --------
        from fern.policy_file import PreviewRuleMatchesRequestType

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.policy_file.preview_rule_matches(
            tailnet="example.com",
            type=PreviewRuleMatchesRequestType.USER,
            preview_for="10.0.0.1:80",
            request={
                "acls": [{"action": "accept", "ports": ["*:*"], "users": ["*"]}],
                "groups": {"group:example": ["user1@example.com", "user2@example.com"]},
                "hosts": {"example-host-1": "100.100.100.100"},
            },
        )
        """
        _response = self._raw_client.preview_rule_matches(
            tailnet, type=type, preview_for=preview_for, request=request, request_options=request_options
        )
        return _response.data

    def validate_and_test_policy_file(
        self,
        tailnet: str,
        *,
        request: ValidateAndTestPolicyFileRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ValidateAndTestPolicyFileResponse:
        """
        This endpoint works in one of two modes, neither of which modifies your current tailnet policy file:

        - Run ACL tests: When the request body contains ACL tests as a JSON array,
          Tailscale runs ACL tests against the tailnet's current policy file.
          Learn more about [ACL tests](https://tailscale.com/kb/1337/acl-syntax#tests).
        - Validate a new policy file: When the request body is a JSON object,
          Tailscale interprets the body as a hypothetical new tailnet policy file with new ACLs,
          including any new rules and tests.
          It validates that the policy file is parsable and runs tests to validate the existing rules.

        In either case, this method does not modify the tailnet policy file in any way.

        OAuth Scope: `policy_file:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        request : ValidateAndTestPolicyFileRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidateAndTestPolicyFileResponse
            Validation or tests have run. An empty response body implies passing validation or tests.

        Examples
        --------
        from fern.policy_file import ValidateAndTestPolicyFileRequestBodyZeroItem

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.policy_file.validate_and_test_policy_file(
            tailnet="example.com",
            request=[
                ValidateAndTestPolicyFileRequestBodyZeroItem(
                    src="user1@example.com",
                    accept=["example-host-1:22"],
                    deny=["example-host-2:100"],
                )
            ],
        )
        """
        _response = self._raw_client.validate_and_test_policy_file(
            tailnet, request=request, request_options=request_options
        )
        return _response.data


class AsyncPolicyFileClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPolicyFileClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPolicyFileClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPolicyFileClient
        """
        return self._raw_client

    async def get_policy_file(
        self,
        tailnet: str,
        *,
        details: typing.Optional[bool] = None,
        accept: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieves the current policy file for the given tailnet;
        this includes the ACL along with the rules and tests that have been defined.

        This method can return the policy file as JSON or HuJSON, depending on the Accept header.
        The response also includes an `ETag` header, which can be optionally included when [setting the policy file](#tag/policyfile/post/tailnet/{tailnet}/acl) to avoid missed updates.

        Learn more about [policy file ACL syntax](https://tailscale.com/kb/1337/acl-syntax).

        OAuth Scope: `policy_file:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        details : typing.Optional[bool]
            Request a detailed description of the tailnet policy file by providing `details=true` in the URL query string.
            Supplying any other value for `details`, or not sending the param, is treated as sending `details=false`.
            If using this, do not supply an `Accept` parameter in the header.

            The response will contain a JSON object with the fields:
            - `acl`: a base64-encoded string representation of the huJSON format.
            - `warnings`: array of strings for syntactically valid but nonsensical entries.
            - `errors`: an array of strings for parsing failures.

        accept : typing.Optional[str]
            Response is encoded as JSON if `application/json` is requested, otherwise HuJSON will be returned.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policy_file.get_policy_file(
                tailnet="example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_policy_file(
            tailnet, details=details, accept=accept, request_options=request_options
        )
        return _response.data

    async def set_policy_file(
        self,
        tailnet: str,
        *,
        request: typing.Dict[str, typing.Any],
        accept: typing.Optional[str] = None,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Sets the ACL for the given tailnet. HuJSON and JSON are both accepted inputs.
        An `If-Match` header can be set to avoid missed updates.

        On success, returns the updated ACL in JSON or HuJSON according to the `Accept` header.
        Otherwise, errors are returned for incorrectly defined ACLs, ACLs with failing tests on attempted updates, and mismatched `If-Match` header and `ETag`.

        Learn more about [policy file ACL syntax](https://tailscale.com/kb/1337/acl-syntax).

        OAuth Scope: `policy_file`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        request : typing.Dict[str, typing.Any]

        accept : typing.Optional[str]
            Response is encoded as JSON if `application/json` is requested, otherwise HuJSON will be returned.

        if_match : typing.Optional[str]
            This is a safety mechanism to avoid overwriting other users' updates to the tailnet policy file.

            - Set the `If-Match` value to that of the `ETag` header returned in a `GET` request to `/api/v2/tailnet/{tailnet}/acl`.
              Tailscale compares the `ETag` value in your request to that of the current tailnet file and only replaces the file if there's a match.
              (A mismatch indicates that another update has been made to the file.) For example: `-H "If-Match: \\"e0b2816b418\\""`.
            - Alternately, set the `If-Match` value to `ts-default` to ensure that the policy file is replaced *only if the current policy file is still the untouched default created automatically* for each tailnet.
              For example: `-H "If-Match: \\"ts-default\\""`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policy_file.set_policy_file(
                tailnet="example.com",
                request={
                    "acls": [{"action": "accept", "ports": ["*:*"], "users": ["*"]}],
                    "groups": {
                        "group:example": ["user1@example.com", "user2@example.com"]
                    },
                    "hosts": {"example-host-1": "100.100.100.100"},
                },
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_policy_file(
            tailnet, request=request, accept=accept, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def preview_rule_matches(
        self,
        tailnet: str,
        *,
        type: PreviewRuleMatchesRequestType,
        preview_for: str,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PreviewRuleMatchesResponse:
        """
        When given a user or IP port to match against,
        returns the tailnet policy rules that apply to that resource,
        without saving the policy file to the server.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        type : PreviewRuleMatchesRequestType
            Specify for which type of resource (user or IP port) matching rules are to be fetched.
            Read about [previewing changes in the admin console](https://tailscale.com/kb/1018/#previewing-changes).

            OAuth Scope: `policy_file:read`.

        preview_for : str
            - If `type` is `user`, provide the email of a valid user with registered machines.
            - If `type` is `ipport`, provide an IP address + port: `10.0.0.1:80`.

            The supplied policy file is queried with this parameter to determine which rules match.

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreviewRuleMatchesResponse
            The list of rules that apply to the resource.

        Examples
        --------
        import asyncio

        from fern.policy_file import PreviewRuleMatchesRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policy_file.preview_rule_matches(
                tailnet="example.com",
                type=PreviewRuleMatchesRequestType.USER,
                preview_for="10.0.0.1:80",
                request={
                    "acls": [{"action": "accept", "ports": ["*:*"], "users": ["*"]}],
                    "groups": {
                        "group:example": ["user1@example.com", "user2@example.com"]
                    },
                    "hosts": {"example-host-1": "100.100.100.100"},
                },
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preview_rule_matches(
            tailnet, type=type, preview_for=preview_for, request=request, request_options=request_options
        )
        return _response.data

    async def validate_and_test_policy_file(
        self,
        tailnet: str,
        *,
        request: ValidateAndTestPolicyFileRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ValidateAndTestPolicyFileResponse:
        """
        This endpoint works in one of two modes, neither of which modifies your current tailnet policy file:

        - Run ACL tests: When the request body contains ACL tests as a JSON array,
          Tailscale runs ACL tests against the tailnet's current policy file.
          Learn more about [ACL tests](https://tailscale.com/kb/1337/acl-syntax#tests).
        - Validate a new policy file: When the request body is a JSON object,
          Tailscale interprets the body as a hypothetical new tailnet policy file with new ACLs,
          including any new rules and tests.
          It validates that the policy file is parsable and runs tests to validate the existing rules.

        In either case, this method does not modify the tailnet policy file in any way.

        OAuth Scope: `policy_file:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        request : ValidateAndTestPolicyFileRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidateAndTestPolicyFileResponse
            Validation or tests have run. An empty response body implies passing validation or tests.

        Examples
        --------
        import asyncio

        from fern.policy_file import ValidateAndTestPolicyFileRequestBodyZeroItem

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policy_file.validate_and_test_policy_file(
                tailnet="example.com",
                request=[
                    ValidateAndTestPolicyFileRequestBodyZeroItem(
                        src="user1@example.com",
                        accept=["example-host-1:22"],
                        deny=["example-host-2:100"],
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_and_test_policy_file(
            tailnet, request=request, request_options=request_options
        )
        return _response.data

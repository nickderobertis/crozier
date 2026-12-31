

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawContactsClient, RawContactsClient
from .types.get_contacts_response import GetContactsResponse
from .types.resend_contact_verification_email_request_contact_type import (
    ResendContactVerificationEmailRequestContactType,
)
from .types.update_contact_request_contact_type import UpdateContactRequestContactType


OMIT = typing.cast(typing.Any, ...)


class ContactsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawContactsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawContactsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawContactsClient
        """
        return self._raw_client

    def get_contacts(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetContactsResponse:
        """
        Retrieve the tailnet's current contacts.

        OAuth Scope: `account_settings:read`.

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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetContactsResponse
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.contacts.get_contacts(
            tailnet="example.com",
        )
        """
        _response = self._raw_client.get_contacts(tailnet, request_options=request_options)
        return _response.data

    def update_contact(
        self,
        tailnet: str,
        contact_type: UpdateContactRequestContactType,
        *,
        email: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update the preferences for this type of contact. If the email address has changed, the system will send a verification email to confirm the change.

        OAuth Scope: `account_settings`.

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

        contact_type : UpdateContactRequestContactType
            Type of contact.

        email : str
            The contact's email address.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.contacts import UpdateContactRequestContactType

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.contacts.update_contact(
            tailnet="example.com",
            contact_type=UpdateContactRequestContactType.ACCOUNT,
            email="newuser@example.com",
        )
        """
        _response = self._raw_client.update_contact(tailnet, contact_type, email=email, request_options=request_options)
        return _response.data

    def resend_contact_verification_email(
        self,
        tailnet: str,
        contact_type: ResendContactVerificationEmailRequestContactType,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Resends the verification email for this contact, if and only if verification is still pending.

        OAuth Scope: `account_settings`.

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

        contact_type : ResendContactVerificationEmailRequestContactType
            Type of contact.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.contacts import ResendContactVerificationEmailRequestContactType

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.contacts.resend_contact_verification_email(
            tailnet="example.com",
            contact_type=ResendContactVerificationEmailRequestContactType.ACCOUNT,
        )
        """
        _response = self._raw_client.resend_contact_verification_email(
            tailnet, contact_type, request_options=request_options
        )
        return _response.data


class AsyncContactsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawContactsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawContactsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawContactsClient
        """
        return self._raw_client

    async def get_contacts(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetContactsResponse:
        """
        Retrieve the tailnet's current contacts.

        OAuth Scope: `account_settings:read`.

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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetContactsResponse
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.contacts.get_contacts(
                tailnet="example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_contacts(tailnet, request_options=request_options)
        return _response.data

    async def update_contact(
        self,
        tailnet: str,
        contact_type: UpdateContactRequestContactType,
        *,
        email: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update the preferences for this type of contact. If the email address has changed, the system will send a verification email to confirm the change.

        OAuth Scope: `account_settings`.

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

        contact_type : UpdateContactRequestContactType
            Type of contact.

        email : str
            The contact's email address.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.contacts import UpdateContactRequestContactType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.contacts.update_contact(
                tailnet="example.com",
                contact_type=UpdateContactRequestContactType.ACCOUNT,
                email="newuser@example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_contact(
            tailnet, contact_type, email=email, request_options=request_options
        )
        return _response.data

    async def resend_contact_verification_email(
        self,
        tailnet: str,
        contact_type: ResendContactVerificationEmailRequestContactType,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Resends the verification email for this contact, if and only if verification is still pending.

        OAuth Scope: `account_settings`.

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

        contact_type : ResendContactVerificationEmailRequestContactType
            Type of contact.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.contacts import ResendContactVerificationEmailRequestContactType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.contacts.resend_contact_verification_email(
                tailnet="example.com",
                contact_type=ResendContactVerificationEmailRequestContactType.ACCOUNT,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resend_contact_verification_email(
            tailnet, contact_type, request_options=request_options
        )
        return _response.data

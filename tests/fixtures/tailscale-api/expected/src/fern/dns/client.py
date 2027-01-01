

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.dns_configuration import DnsConfiguration
from ..types.dns_configuration_preferences import DnsConfigurationPreferences
from ..types.dns_configuration_resolver import DnsConfigurationResolver
from ..types.dns_preferences import DnsPreferences
from ..types.dns_search_paths import DnsSearchPaths
from ..types.split_dns import SplitDns
from .raw_client import AsyncRawDnsClient, RawDnsClient
from .types.list_dns_nameservers_response import ListDnsNameserversResponse
from .types.set_dns_nameservers_response import SetDnsNameserversResponse


OMIT = typing.cast(typing.Any, ...)


class DnsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDnsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDnsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDnsClient
        """
        return self._raw_client

    def list_dns_nameservers(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListDnsNameserversResponse:
        """
        Lists the global DNS nameservers for a tailnet.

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
        ListDnsNameserversResponse
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dns.list_dns_nameservers(
            tailnet="example.com",
        )
        """
        _response = self._raw_client.list_dns_nameservers(tailnet, request_options=request_options)
        return _response.data

    def set_dns_nameservers(
        self,
        tailnet: str,
        *,
        dns: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SetDnsNameserversResponse:
        """
        Replaces the list of global DNS nameservers for the given tailnet with the list supplied in the request.

        Note that changing the list of DNS nameservers may also affect the status of MagicDNS (if MagicDNS is on; learn about [MagicDNS](https://tailscale.com/kb/1081)).
        If all nameservers have been removed, MagicDNS will be automatically disabled (until explicitly turned back on by the user).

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

        dns : typing.Optional[typing.Sequence[str]]
            DNS nameservers.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SetDnsNameserversResponse
            Succesful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dns.set_dns_nameservers(
            tailnet="example.com",
        )
        """
        _response = self._raw_client.set_dns_nameservers(tailnet, dns=dns, request_options=request_options)
        return _response.data

    def get_dns_preferences(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DnsPreferences:
        """
        Retrieves the DNS preferences that are currently set for the given tailnet.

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
        DnsPreferences
            Succesful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dns.get_dns_preferences(
            tailnet="example.com",
        )
        """
        _response = self._raw_client.get_dns_preferences(tailnet, request_options=request_options)
        return _response.data

    def set_dns_preferences(
        self, tailnet: str, *, magic_dns: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> DnsPreferences:
        """
        Set the DNS preferences for a tailnet; specifically, the MagicDNS setting.
        Note that MagicDNS is dependent on DNS servers.
        Learn about [MagicDNS](https://tailscale.com/kb/1081).

        If there is at least one DNS server, then MagicDNS can be enabled.
        Otherwise, it returns an error.

        Note that removing all nameservers will turn off MagicDNS.
        To reenable it, nameservers must be added back, and MagicDNS must be explicitly turned on.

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

        magic_dns : bool
            Whether MagicDNS is active for this tailnet.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DnsPreferences
            Succesful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dns.set_dns_preferences(
            tailnet="example.com",
            magic_dns=True,
        )
        """
        _response = self._raw_client.set_dns_preferences(tailnet, magic_dns=magic_dns, request_options=request_options)
        return _response.data

    def list_dns_search_paths(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DnsSearchPaths:
        """
        Retrieves the list of search paths, also referred to as *search domains*, that is currently set for the given tailnet.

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
        DnsSearchPaths
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dns.list_dns_search_paths(
            tailnet="example.com",
        )
        """
        _response = self._raw_client.list_dns_search_paths(tailnet, request_options=request_options)
        return _response.data

    def set_dns_search_paths(
        self,
        tailnet: str,
        *,
        search_paths: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DnsSearchPaths:
        """
        Replaces the list of search paths for the given tailnet.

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

        search_paths : typing.Sequence[str]
            The search domains for the given tailnet.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DnsSearchPaths
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dns.set_dns_search_paths(
            tailnet="example.com",
            search_paths=["user1.example.com", "user2.example.com"],
        )
        """
        _response = self._raw_client.set_dns_search_paths(
            tailnet, search_paths=search_paths, request_options=request_options
        )
        return _response.data

    def get_split_dns(self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None) -> SplitDns:
        """
        Retrieves the split DNS settings, which is a map from domains to lists of nameservers, that is currently set for the given tailnet.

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
        SplitDns
            Succesful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dns.get_split_dns(
            tailnet="example.com",
        )
        """
        _response = self._raw_client.get_split_dns(tailnet, request_options=request_options)
        return _response.data

    def set_split_dns(
        self, tailnet: str, *, request: SplitDns, request_options: typing.Optional[RequestOptions] = None
    ) -> SplitDns:
        """
        Replaces the split DNS settings for a given tailnet.
        Setting the value of a mapping to `null` clears the nameservers for that domain.
        Sending an empty object clears nameservers for all domains.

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

        request : SplitDns

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SplitDns
            Succesful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dns.set_split_dns(
            tailnet="example.com",
            request={"example.com": ["1.1.1.1", "1.2.3.4"], "other.com": ["2.2.2.2"]},
        )
        """
        _response = self._raw_client.set_split_dns(tailnet, request=request, request_options=request_options)
        return _response.data

    def update_split_dns(
        self, tailnet: str, *, request: SplitDns, request_options: typing.Optional[RequestOptions] = None
    ) -> SplitDns:
        """
        Performs partial updates of the split DNS settings for a given tailnet.
        Only domains specified in the request map will be modified.
        Setting the value of a mapping to `null` clears the nameservers for that domain.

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

        request : SplitDns

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SplitDns
            Succesful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dns.update_split_dns(
            tailnet="example.com",
            request={"example.com": ["1.1.1.1", "1.2.3.4"], "other.com": ["2.2.2.2"]},
        )
        """
        _response = self._raw_client.update_split_dns(tailnet, request=request, request_options=request_options)
        return _response.data

    def get_dns_configuration(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DnsConfiguration:
        """
        Retrieves the full DNS configuration for a tailnet, including global nameservers, split DNS routes, search paths, and MagicDNS configuration.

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
        DnsConfiguration
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dns.get_dns_configuration(
            tailnet="example.com",
        )
        """
        _response = self._raw_client.get_dns_configuration(tailnet, request_options=request_options)
        return _response.data

    def set_dns_configuration(
        self,
        tailnet: str,
        *,
        nameservers: typing.Optional[typing.Sequence[DnsConfigurationResolver]] = OMIT,
        split_dns: typing.Optional[typing.Dict[str, typing.Optional[typing.Sequence[DnsConfigurationResolver]]]] = OMIT,
        search_paths: typing.Optional[typing.Sequence[str]] = OMIT,
        preferences: typing.Optional[DnsConfigurationPreferences] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DnsConfiguration:
        """
        Replaces the DNS configuration for the given tailnet.

        - `nameservers` defines the global resolvers to use when `preferences.overrideLocalDNS` is true.
        - `splitDNS` maps DNS name suffixes (domains) to lists of resolvers for Split DNS.
        - `searchPaths` sets custom DNS search domain paths.
        - `preferences.overrideLocalDNS` controls whether resolvers in `nameservers` override the local OS configuration (true) or are used or local resolvers are used (false). Defaults to false.
        - `preferences.magicDNS` enables MagicDNS. Defaults to false.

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

        nameservers : typing.Optional[typing.Sequence[DnsConfigurationResolver]]
            Global DNS resolvers to use. If `preferences.overrideLocalDNS` is true, these override the local OS configuration; otherwise they are used as fallback resolvers.

        split_dns : typing.Optional[typing.Dict[str, typing.Optional[typing.Sequence[DnsConfigurationResolver]]]]
            Map of DNS name suffixes (domains) to lists of resolvers for Split DNS and advanced routing overlays.

        search_paths : typing.Optional[typing.Sequence[str]]
            Search domain paths to apply.

        preferences : typing.Optional[DnsConfigurationPreferences]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DnsConfiguration
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dns.set_dns_configuration(
            tailnet="example.com",
        )
        """
        _response = self._raw_client.set_dns_configuration(
            tailnet,
            nameservers=nameservers,
            split_dns=split_dns,
            search_paths=search_paths,
            preferences=preferences,
            request_options=request_options,
        )
        return _response.data


class AsyncDnsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDnsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDnsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDnsClient
        """
        return self._raw_client

    async def list_dns_nameservers(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListDnsNameserversResponse:
        """
        Lists the global DNS nameservers for a tailnet.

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
        ListDnsNameserversResponse
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dns.list_dns_nameservers(
                tailnet="example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_dns_nameservers(tailnet, request_options=request_options)
        return _response.data

    async def set_dns_nameservers(
        self,
        tailnet: str,
        *,
        dns: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SetDnsNameserversResponse:
        """
        Replaces the list of global DNS nameservers for the given tailnet with the list supplied in the request.

        Note that changing the list of DNS nameservers may also affect the status of MagicDNS (if MagicDNS is on; learn about [MagicDNS](https://tailscale.com/kb/1081)).
        If all nameservers have been removed, MagicDNS will be automatically disabled (until explicitly turned back on by the user).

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

        dns : typing.Optional[typing.Sequence[str]]
            DNS nameservers.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SetDnsNameserversResponse
            Succesful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dns.set_dns_nameservers(
                tailnet="example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_dns_nameservers(tailnet, dns=dns, request_options=request_options)
        return _response.data

    async def get_dns_preferences(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DnsPreferences:
        """
        Retrieves the DNS preferences that are currently set for the given tailnet.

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
        DnsPreferences
            Succesful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dns.get_dns_preferences(
                tailnet="example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dns_preferences(tailnet, request_options=request_options)
        return _response.data

    async def set_dns_preferences(
        self, tailnet: str, *, magic_dns: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> DnsPreferences:
        """
        Set the DNS preferences for a tailnet; specifically, the MagicDNS setting.
        Note that MagicDNS is dependent on DNS servers.
        Learn about [MagicDNS](https://tailscale.com/kb/1081).

        If there is at least one DNS server, then MagicDNS can be enabled.
        Otherwise, it returns an error.

        Note that removing all nameservers will turn off MagicDNS.
        To reenable it, nameservers must be added back, and MagicDNS must be explicitly turned on.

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

        magic_dns : bool
            Whether MagicDNS is active for this tailnet.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DnsPreferences
            Succesful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dns.set_dns_preferences(
                tailnet="example.com",
                magic_dns=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_dns_preferences(
            tailnet, magic_dns=magic_dns, request_options=request_options
        )
        return _response.data

    async def list_dns_search_paths(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DnsSearchPaths:
        """
        Retrieves the list of search paths, also referred to as *search domains*, that is currently set for the given tailnet.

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
        DnsSearchPaths
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dns.list_dns_search_paths(
                tailnet="example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_dns_search_paths(tailnet, request_options=request_options)
        return _response.data

    async def set_dns_search_paths(
        self,
        tailnet: str,
        *,
        search_paths: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DnsSearchPaths:
        """
        Replaces the list of search paths for the given tailnet.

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

        search_paths : typing.Sequence[str]
            The search domains for the given tailnet.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DnsSearchPaths
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dns.set_dns_search_paths(
                tailnet="example.com",
                search_paths=["user1.example.com", "user2.example.com"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_dns_search_paths(
            tailnet, search_paths=search_paths, request_options=request_options
        )
        return _response.data

    async def get_split_dns(self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None) -> SplitDns:
        """
        Retrieves the split DNS settings, which is a map from domains to lists of nameservers, that is currently set for the given tailnet.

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
        SplitDns
            Succesful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dns.get_split_dns(
                tailnet="example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_split_dns(tailnet, request_options=request_options)
        return _response.data

    async def set_split_dns(
        self, tailnet: str, *, request: SplitDns, request_options: typing.Optional[RequestOptions] = None
    ) -> SplitDns:
        """
        Replaces the split DNS settings for a given tailnet.
        Setting the value of a mapping to `null` clears the nameservers for that domain.
        Sending an empty object clears nameservers for all domains.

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

        request : SplitDns

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SplitDns
            Succesful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dns.set_split_dns(
                tailnet="example.com",
                request={
                    "example.com": ["1.1.1.1", "1.2.3.4"],
                    "other.com": ["2.2.2.2"],
                },
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_split_dns(tailnet, request=request, request_options=request_options)
        return _response.data

    async def update_split_dns(
        self, tailnet: str, *, request: SplitDns, request_options: typing.Optional[RequestOptions] = None
    ) -> SplitDns:
        """
        Performs partial updates of the split DNS settings for a given tailnet.
        Only domains specified in the request map will be modified.
        Setting the value of a mapping to `null` clears the nameservers for that domain.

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

        request : SplitDns

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SplitDns
            Succesful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dns.update_split_dns(
                tailnet="example.com",
                request={
                    "example.com": ["1.1.1.1", "1.2.3.4"],
                    "other.com": ["2.2.2.2"],
                },
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_split_dns(tailnet, request=request, request_options=request_options)
        return _response.data

    async def get_dns_configuration(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DnsConfiguration:
        """
        Retrieves the full DNS configuration for a tailnet, including global nameservers, split DNS routes, search paths, and MagicDNS configuration.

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
        DnsConfiguration
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dns.get_dns_configuration(
                tailnet="example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dns_configuration(tailnet, request_options=request_options)
        return _response.data

    async def set_dns_configuration(
        self,
        tailnet: str,
        *,
        nameservers: typing.Optional[typing.Sequence[DnsConfigurationResolver]] = OMIT,
        split_dns: typing.Optional[typing.Dict[str, typing.Optional[typing.Sequence[DnsConfigurationResolver]]]] = OMIT,
        search_paths: typing.Optional[typing.Sequence[str]] = OMIT,
        preferences: typing.Optional[DnsConfigurationPreferences] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DnsConfiguration:
        """
        Replaces the DNS configuration for the given tailnet.

        - `nameservers` defines the global resolvers to use when `preferences.overrideLocalDNS` is true.
        - `splitDNS` maps DNS name suffixes (domains) to lists of resolvers for Split DNS.
        - `searchPaths` sets custom DNS search domain paths.
        - `preferences.overrideLocalDNS` controls whether resolvers in `nameservers` override the local OS configuration (true) or are used or local resolvers are used (false). Defaults to false.
        - `preferences.magicDNS` enables MagicDNS. Defaults to false.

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

        nameservers : typing.Optional[typing.Sequence[DnsConfigurationResolver]]
            Global DNS resolvers to use. If `preferences.overrideLocalDNS` is true, these override the local OS configuration; otherwise they are used as fallback resolvers.

        split_dns : typing.Optional[typing.Dict[str, typing.Optional[typing.Sequence[DnsConfigurationResolver]]]]
            Map of DNS name suffixes (domains) to lists of resolvers for Split DNS and advanced routing overlays.

        search_paths : typing.Optional[typing.Sequence[str]]
            Search domain paths to apply.

        preferences : typing.Optional[DnsConfigurationPreferences]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DnsConfiguration
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dns.set_dns_configuration(
                tailnet="example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_dns_configuration(
            tailnet,
            nameservers=nameservers,
            split_dns=split_dns,
            search_paths=search_paths,
            preferences=preferences,
            request_options=request_options,
        )
        return _response.data

"""Keep all SDK tests offline, including client construction in examples."""

import socket

import pytest


def reject_network(*args, **kwargs):
    """Fail before any resolution or connection to an external host.

    Args:
        *args: Socket call parameters.
        **kwargs: Socket call options.
    """
    pytest.fail("Unexpected network access. Install a mock transport.")


@pytest.fixture(autouse=True)
def offline(monkeypatch):
    """Intercept outbound connections, including environment proxies.

    Args:
        monkeypatch: Restore the original sockets at teardown.
    """
    monkeypatch.setattr(socket, "getaddrinfo", reject_network)
    monkeypatch.setattr(socket.socket, "connect", reject_network)
    monkeypatch.setattr(socket.socket, "connect_ex", reject_network)

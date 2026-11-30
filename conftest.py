
import pytest

from config.settings import ENVIRONMENTS


def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default="demo",
        choices=list(ENVIRONMENTS),
        help="Environment to test",
    )


@pytest.fixture(scope="session")
def base_url(request):
    """Get the base url from Environments"""
    env_name = request.config.getoption("--env")
    return ENVIRONMENTS[env_name]

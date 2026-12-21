import pytest
from playwright.sync_api import sync_playwright


def pytest_addoption(parser):
    """registering ini key so it can fall back to pytest.ini
    We do NOT use parser.addoption for CLI flags already in the playwright plugin.
    If we wnat any addition CLI addoption we can register

    """

    parser.addini("api_base_url", help="API url setting")

    #CLI
    parser.addoption("--api_base_url", action="store", help=" API Base URL")


#-----------------------------------------------------
# FIXTURE 1:starting playwright instance and returning playwright instance to create context
#-------------------------------------------------------

@pytest.fixture(scope="session")
def playwright_instance():

    playwright=sync_playwright().start()
    yield playwright
    playwright.stop()

# ----------------------------------------------------------------------------
# FIXTURE 4 - api reuwst context for api automation
# ----------------------------------------------------------------------------
@pytest.fixture(scope="session")
def request_context(playwright_instance,request):
    api_base_url=request.config.getoption("--api_base_url")
    if api_base_url is None:
        api_base_url=request.config.getini("api_base_url")
    request_context=playwright_instance.request.new_context(base_url=api_base_url)
    yield request_context
    request_context.dispose()
    

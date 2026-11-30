import pytest

from pardata.mapreduce import make_pool


@pytest.fixture(scope="module")
def pool():
    """Starting processes is slow, so one pool is shared by every test in a file (scope="module")."""
    with make_pool(2) as shared:
        yield shared

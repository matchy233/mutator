import os

import pytest


@pytest.fixture
def link_directory():
    def link(path, target):
        if os.name == "nt":
            import _winapi

            _winapi.CreateJunction(str(target), str(path))
        else:
            path.symlink_to(target)

    return link

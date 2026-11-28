# SPDX-License-Identifier: Apache-2.0

import pyrfc


def test_exception_surface_is_always_importable():
    assert "RFCError" in pyrfc.__all__
    assert "CommunicationError" in pyrfc.__all__
    assert pyrfc.__version_info__ == tuple(pyrfc.__version__.split("."))


def test_extension_availability_is_reported_honestly():
    if pyrfc._extension_error is None:
        assert "Connection" in pyrfc.__all__
        assert hasattr(pyrfc, "Connection")
    else:
        assert "Connection" not in pyrfc.__all__
        assert isinstance(pyrfc._extension_error, Exception)

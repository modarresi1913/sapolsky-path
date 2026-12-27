"""Blocking deletion-completeness test placeholder for M2 (WP-M2-4).

From M2 exit onward this test is blocking: it must drive a full session on
staging, delete it through the self-service endpoint, and assert that the
graph, logs, and exports are gone within 72 h. Until the deletion service
exists, it is reported as skipped so CI stays green during the bootstrap.
"""
import pytest


@pytest.mark.skip(reason="deletion service lands in WP-M2-4; becomes blocking at M2 exit")
def test_full_deletion():
    assert False, "not implemented yet"

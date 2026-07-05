"""Test configuration for CNAPP Agent."""

import pytest


@pytest.fixture
def agent_config():
    return {"name": "cnapp-agent", "category": "Security AI"}

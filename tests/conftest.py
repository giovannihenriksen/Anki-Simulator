"""
Shared pytest fixtures for Anki Simulator testing.

This module provides common fixtures that can be used across all test modules.
"""

import json
import tempfile
from pathlib import Path
from typing import Any, Dict, Generator
from unittest.mock import Mock

import pytest


@pytest.fixture
def temp_dir() -> Generator[Path, None, None]:
    """Create a temporary directory for test files."""
    with tempfile.TemporaryDirectory() as temp_path:
        yield Path(temp_path)


@pytest.fixture
def temp_file(temp_dir: Path) -> Generator[Path, None, None]:
    """Create a temporary file for testing."""
    temp_file_path = temp_dir / "test_file.txt"
    temp_file_path.touch()
    yield temp_file_path


@pytest.fixture
def sample_config() -> Dict[str, Any]:
    """Provide a sample configuration dictionary for testing."""
    return {
        "deckConfigId": 1,
        "days": 365,
        "startingEase": 2500,
        "easyBonusModifier": 1.3,
        "hardIntervalModifier": 1.2,
        "maxInterval": 36500,
        "enable_load_balance": True,
        "loadBalanceModifier": 1.0
    }


@pytest.fixture
def sample_config_json(temp_dir: Path, sample_config: Dict[str, Any]) -> Path:
    """Create a temporary JSON config file with sample data."""
    config_file = temp_dir / "config.json"
    with open(config_file, 'w') as f:
        json.dump(sample_config, f, indent=2)
    return config_file


@pytest.fixture
def mock_anki_collection():
    """Mock Anki collection object for testing."""
    mock_collection = Mock()
    mock_collection.decks.count.return_value = 5
    mock_collection.findCards.return_value = [1, 2, 3, 4, 5]
    mock_collection.getCard.return_value = Mock(
        id=1,
        due=1,
        ivl=1,
        factor=2500,
        type=2,
        queue=2
    )
    return mock_collection


@pytest.fixture
def mock_anki_deck():
    """Mock Anki deck object for testing."""
    return Mock(
        id=1,
        name="Test Deck",
        conf={"new": {"ints": [1, 4, 7]}, "rev": {"ease4": 1.3}}
    )


@pytest.fixture
def mock_anki_card():
    """Mock Anki card object for testing."""
    return Mock(
        id=1,
        nid=1,
        due=1,
        ivl=1,
        factor=2500,
        reps=5,
        lapses=1,
        type=2,
        queue=2,
        left=3
    )


@pytest.fixture
def mock_qt_widget():
    """Mock Qt widget for GUI testing."""
    widget = Mock()
    widget.show = Mock()
    widget.hide = Mock()
    widget.close = Mock()
    widget.update = Mock()
    return widget


@pytest.fixture
def mock_qt_application():
    """Mock Qt application for GUI testing."""
    app = Mock()
    app.exec_ = Mock(return_value=0)
    app.quit = Mock()
    return app


@pytest.fixture
def sample_review_data():
    """Provide sample review simulation data."""
    return {
        "reviews_per_day": [10, 15, 12, 8, 20],
        "retention_rate": 0.85,
        "average_ease": 2.4,
        "total_reviews": 65
    }


@pytest.fixture
def sample_collection_stats():
    """Provide sample collection statistics."""
    return {
        "total_cards": 1000,
        "new_cards": 50,
        "learning_cards": 25,
        "review_cards": 925,
        "suspended_cards": 0
    }


@pytest.fixture(autouse=True)
def cleanup_temp_files():
    """Automatically clean up any temporary files created during tests."""
    yield
    # Cleanup code would go here if needed
    pass


# Pytest markers configuration
pytest_plugins = []

def pytest_configure(config):
    """Configure custom pytest markers."""
    config.addinivalue_line(
        "markers", "unit: mark test as a unit test"
    )
    config.addinivalue_line(
        "markers", "integration: mark test as an integration test"
    )
    config.addinivalue_line(
        "markers", "slow: mark test as slow running"
    )
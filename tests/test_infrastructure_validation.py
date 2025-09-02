"""
Infrastructure validation tests.

These tests verify that the testing infrastructure is properly configured
and working correctly. They do not test the actual application code.
"""

import sys
from pathlib import Path

import pytest


class TestInfrastructureValidation:
    """Test suite to validate the testing infrastructure setup."""

    def test_python_version(self):
        """Test that Python version meets minimum requirements."""
        assert sys.version_info >= (3, 8), "Python 3.8+ is required"

    def test_project_structure(self):
        """Test that required project directories exist."""
        project_root = Path(__file__).parent.parent
        
        # Check main source directory
        src_dir = project_root / "src" / "anki_simulator"
        assert src_dir.exists(), "Source directory should exist"
        assert (src_dir / "__init__.py").exists(), "Source __init__.py should exist"
        
        # Check testing directories
        tests_dir = project_root / "tests"
        assert tests_dir.exists(), "Tests directory should exist"
        assert (tests_dir / "__init__.py").exists(), "Tests __init__.py should exist"
        assert (tests_dir / "unit").exists(), "Unit tests directory should exist"
        assert (tests_dir / "integration").exists(), "Integration tests directory should exist"

    def test_pyproject_toml_exists(self):
        """Test that pyproject.toml configuration file exists."""
        project_root = Path(__file__).parent.parent
        pyproject_file = project_root / "pyproject.toml"
        assert pyproject_file.exists(), "pyproject.toml should exist"

    def test_conftest_fixtures_available(self, temp_dir, sample_config):
        """Test that conftest.py fixtures are properly loaded and available."""
        # Test temp_dir fixture
        assert temp_dir.exists(), "temp_dir fixture should provide an existing directory"
        assert temp_dir.is_dir(), "temp_dir should be a directory"
        
        # Test sample_config fixture
        assert isinstance(sample_config, dict), "sample_config should be a dictionary"
        assert "deckConfigId" in sample_config, "sample_config should contain expected keys"

    @pytest.mark.unit
    def test_unit_marker_works(self):
        """Test that the unit marker is properly configured."""
        # This test should run when filtering for unit tests
        assert True

    @pytest.mark.integration
    def test_integration_marker_works(self):
        """Test that the integration marker is properly configured."""
        # This test should run when filtering for integration tests
        assert True

    @pytest.mark.slow
    def test_slow_marker_works(self):
        """Test that the slow marker is properly configured."""
        # This test should run when filtering for slow tests
        assert True

    def test_mock_fixtures_available(self, mock_anki_collection, mock_anki_card):
        """Test that mock fixtures are available and properly configured."""
        # Test mock collection
        assert hasattr(mock_anki_collection, 'decks'), "Mock collection should have decks attribute"
        assert hasattr(mock_anki_collection, 'findCards'), "Mock collection should have findCards method"
        
        # Test mock card
        assert hasattr(mock_anki_card, 'id'), "Mock card should have id attribute"
        assert hasattr(mock_anki_card, 'ivl'), "Mock card should have ivl attribute"

    def test_version_module_exists(self):
        """Test that the version module exists and has proper structure."""
        project_root = Path(__file__).parent.parent
        version_file = project_root / "src" / "anki_simulator" / "_version.py"
        
        assert version_file.exists(), "Version file should exist"
        
        # Read the version file content
        content = version_file.read_text()
        assert '__version__' in content, "Version file should contain __version__"
        assert '"' in content or "'" in content, "Version should be a string"

    def test_coverage_configuration(self):
        """Test that coverage configuration is present in pyproject.toml."""
        project_root = Path(__file__).parent.parent
        pyproject_file = project_root / "pyproject.toml"
        
        content = pyproject_file.read_text()
        assert "[tool.coverage.run]" in content, "Coverage run configuration should be present"
        assert "[tool.coverage.report]" in content, "Coverage report configuration should be present"

    def test_pytest_configuration(self):
        """Test that pytest configuration is present in pyproject.toml."""
        project_root = Path(__file__).parent.parent
        pyproject_file = project_root / "pyproject.toml"
        
        content = pyproject_file.read_text()
        assert "[tool.pytest.ini_options]" in content, "Pytest configuration should be present"
        assert "testpaths" in content, "Test paths should be configured"
        assert "markers" in content, "Custom markers should be configured"


class TestTestingCommands:
    """Test that testing commands are properly configured."""

    def test_poetry_run_pytest_works(self):
        """Test that Poetry run pytest command is available."""
        project_root = Path(__file__).parent.parent
        pyproject_file = project_root / "pyproject.toml"
        
        # Check that pytest is in dev dependencies
        content = pyproject_file.read_text()
        assert "[tool.poetry.group.dev.dependencies]" in content, "Dev dependencies should be configured"
        assert 'pytest = "^7.0"' in content, "Pytest should be in dev dependencies"


# This test validates that the infrastructure is working by actually running a simple test
def test_basic_assertion():
    """Basic test to validate that pytest is working correctly."""
    assert 1 + 1 == 2, "Basic math should work"


def test_fixture_injection_works(temp_dir):
    """Test that fixture dependency injection is working."""
    assert temp_dir is not None, "Fixture injection should work"
    
    # Create a test file to verify temp directory is writable
    test_file = temp_dir / "test.txt"
    test_file.write_text("test content")
    assert test_file.exists(), "Should be able to write to temp directory"
    assert test_file.read_text() == "test content", "Should be able to read from temp file"
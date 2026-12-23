from fastapi import APIRouter

from core.intelligence.test_suite_health import TestSuiteHealthAnalyzer
from core.intelligence.build_stability import BuildStabilityAnalyzer

router = APIRouter()


@router.get("/intelligence/test-suite-health")
def get_test_suite_health():
    """UI-ready test suite health for the HealthPanel."""
    analyzer = TestSuiteHealthAnalyzer()
    return analyzer.analyze({})


@router.get("/intelligence/build-stability")
def get_build_stability():
    """UI-ready build stability for the StabilityPanel."""
    analyzer = BuildStabilityAnalyzer()
    return analyzer.analyze({})

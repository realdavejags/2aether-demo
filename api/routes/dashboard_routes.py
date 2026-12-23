from fastapi import APIRouter

# Intelligence modules
from core.intelligence.dashboard_overview import DashboardOverviewAnalyzer
from core.intelligence.system_health_summary import SystemHealthSummaryAnalyzer
from core.intelligence.test_suite_health import TestSuiteHealthAnalyzer
from core.intelligence.build_stability import BuildStabilityAnalyzer
from core.intelligence.component_health import ComponentHealthAnalyzer
from core.intelligence.failure_trends import FailureTrendsAnalyzer
from core.intelligence.recent_failures import RecentFailuresAnalyzer
from core.intelligence.root_cause_ranking import RootCauseRankingAnalyzer
from core.intelligence.failure_correlation import FailureCorrelationAnalyzer
from core.intelligence.instability_detection import InstabilityDetectionAnalyzer
from core.intelligence.intelligence_fusion import IntelligenceFusionAnalyzer
from core.intelligence.action_engine import ActionEngine


router = APIRouter()


@router.get("/dashboard/overview")
def get_dashboard_overview():
    """
    Returns full dashboard intelligence (UI-ready).
    """

    # -----------------------------
    # Instantiate analyzers
    # -----------------------------
    system_health_analyzer = SystemHealthSummaryAnalyzer()
    test_suite_analyzer = TestSuiteHealthAnalyzer()
    build_stability_analyzer = BuildStabilityAnalyzer()
    component_health_analyzer = ComponentHealthAnalyzer()
    failure_trends_analyzer = FailureTrendsAnalyzer()
    recent_failures_analyzer = RecentFailuresAnalyzer()
    dashboard_analyzer = DashboardOverviewAnalyzer()
    root_cause_analyzer = RootCauseRankingAnalyzer()
    correlation_analyzer = FailureCorrelationAnalyzer()
    instability_analyzer = InstabilityDetectionAnalyzer()
    fusion_analyzer = IntelligenceFusionAnalyzer()
    action_engine = ActionEngine()

    # -----------------------------
    # TEMP: Replace with real data later
    # -----------------------------
    events = []

    # -----------------------------
    # Run base intelligence
    # -----------------------------
    test_suite_health = test_suite_analyzer.analyze({})
    build_stability = build_stability_analyzer.analyze({})
    component_health = component_health_analyzer.analyze({})
    failure_trends = failure_trends_analyzer.analyze({})

    # -----------------------------
    # System health depends on others
    # -----------------------------
    system_health = system_health_analyzer.analyze(
        test_suite_health=test_suite_health,
        build_stability=build_stability,
        component_health=component_health,
        failure_trends=failure_trends,
    )

    # -----------------------------
    # Day 27: Failure Evidence
    # -----------------------------
    recent_failures = recent_failures_analyzer.analyze(events=events)

    # -----------------------------
    # Aggregate everything
    # -----------------------------
    dashboard_data = dashboard_analyzer.analyze(
        system_health=system_health,
        test_suite_health=test_suite_health,
        build_stability=build_stability,
        component_health=component_health,
        failure_trends=failure_trends,
    )

    # -----------------------------
    # Inject evidence layer
    # -----------------------------
    dashboard_data["failure_evidence"] = recent_failures["failure_evidence"]

    # -----------------------------
    # Day 28: Root Cause Ranking
    # -----------------------------
    root_causes = root_cause_analyzer.analyze(
	    failure_evidence=recent_failures["failure_evidence"]
    )

    dashboard_data["root_causes"] = root_causes["root_causes"]

    # -----------------------------
    # Day 29: Failure Correlation
    # -----------------------------
    correlations = correlation_analyzer.analyze(
	    failure_evidence=recent_failures["failure_evidence"]
    )

    dashboard_data["correlations"] = correlations["correlations"]

    # -----------------------------
    # Day 30: Instability Detection
    # -----------------------------
    instability = instability_analyzer.analyze(
	    failure_evidence=recent_failures["failure_evidence"],
	    correlations=correlations["correlations"]
    )

    dashboard_data["instability"] = instability["instability"]

    fusion = fusion_analyzer.analyze(
	    system_health=system_health,
	    root_causes=root_causes["root_causes"],
	    correlations=correlations["correlations"],
	    instability=instability["instability"],
    )

    dashboard_data["fusion"] = fusion["fusion"]

    actions = action_engine.analyze(
	    root_causes=root_causes["root_causes"],
	    instability=instability["instability"],
	    fusion=fusion["fusion"],
    )

    dashboard_data["actions"] = actions["actions"]

    # -----------------------------
    # FINAL RESPONSE (ONLY place with "dashboard")
    # -----------------------------
    return {
        "dashboard": dashboard_data
    }


"""
Seed data for Evaluation Lab
"""
from ..services.snippet_service import SnippetService
from ..models.snippet_models import SnippetCreate
import logging

logger = logging.getLogger(__name__)


def seed_snippets():
    """Seed initial snippets"""
    snippets = [
        SnippetCreate(
            title="Basic Package",
            category="package",
            description="Create a basic SysML v2 package",
            body="""package {{packageName}} {
    // Add model elements here
}""",
            placeholders={"packageName": "Package name"},
            tags="basic,structure",
            source="official"
        ),
        SnippetCreate(
            title="Package with Imports",
            category="import",
            description="Package with standard library imports",
            body="""package {{packageName}} {
    import ScalarValues::*;
    import ISQ::*;

    // Add model elements here
}""",
            placeholders={"packageName": "Package name"},
            tags="import,library",
            source="official"
        ),
        SnippetCreate(
            title="Part Definition",
            category="part_definition",
            description="Define a part with an attribute",
            body="""part def {{partDefName}} {
    attribute {{attributeName}};
}""",
            placeholders={"partDefName": "Part definition name", "attributeName": "Attribute name"},
            tags="part,basic",
            source="official"
        ),
        SnippetCreate(
            title="Part Usage",
            category="part_usage",
            description="Create a part usage",
            body="""part {{partUsageName}} : {{partDefName}};""",
            placeholders={"partUsageName": "Part usage name", "partDefName": "Part definition name"},
            tags="part,usage",
            source="official"
        ),
        SnippetCreate(
            title="Requirement Definition",
            category="requirement",
            description="Define a requirement with documentation",
            body="""requirement def {{requirementName}} {
    doc /*
     * {{requirementText}}
     */
}""",
            placeholders={"requirementName": "Requirement name", "requirementText": "Requirement description"},
            tags="requirement,basic",
            source="official"
        ),
        SnippetCreate(
            title="Action Definition",
            category="action",
            description="Define an action behavior",
            body="""action def {{actionName}} {
    // Add action behavior here
}""",
            placeholders={"actionName": "Action name"},
            tags="action,behavior",
            source="official"
        ),
        SnippetCreate(
            title="Documentation Block",
            category="documentation",
            description="Add documentation to a model element",
            body="""doc /*
 * {{documentationText}}
 */""",
            placeholders={"documentationText": "Documentation text"},
            tags="doc,comment",
            source="official"
        ),
        SnippetCreate(
            title="External Interface Pattern",
            category="interface",
            description="Experimental interface pattern between two parts",
            body="""part def {{sourcePart}} {
}

part def {{targetPart}} {
}

// Experimental placeholder: refine using official SysML v2 interface/connection syntax.
// See SysML-v2-Release examples for proper interface definitions.""",
            placeholders={"sourcePart": "Source part name", "targetPart": "Target part name"},
            tags="interface,connection,experimental",
            source="experimental"
        ),
        SnippetCreate(
            title="Mission Thread Skeleton",
            category="mission",
            description="Skeleton for a mission thread pattern",
            body="""package {{missionThreadName}} {
    part def MissionSystem {
        // Add participating parts here
    }

    action def ExecuteMissionThread {
        // Add mission behavior steps here
    }
}""",
            placeholders={"missionThreadName": "Mission thread name"},
            tags="mission,pattern",
            source="work-pattern"
        ),
    ]

    for snippet_data in snippets:
        try:
            snippet_id = SnippetService.create_snippet(snippet_data)
            if snippet_id:
                logger.info(f"Created snippet: {snippet_data.title}")
        except Exception as e:
            logger.error(f"Failed to create snippet {snippet_data.title}: {e}")


def seed_initial_data():
    """Seed all initial data"""
    logger.info("Seeding database with initial data...")
    seed_snippets()
    logger.info("Database seeding complete")

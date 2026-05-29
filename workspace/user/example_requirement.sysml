package RequirementExample {
	private import Requirements::*;

	requirement <'REQ-001'> SystemRequirement {
		doc /* The system shall perform basic functions */

		requirement <'REQ-001.1'> FunctionalRequirement {
			doc /* The system shall process inputs */
		}

		requirement <'REQ-001.2'> PerformanceRequirement {
			doc /* The system shall respond within 100ms */
		}
	}
}

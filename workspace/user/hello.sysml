package HelloWorld {
	doc /*
	 * Simple Hello World example for SysML v2
	 */

	part def Vehicle {
		doc /* A vehicle with basic properties */

		attribute mass;
		attribute speed;

		part engine {
			doc /* Engine subsystem */
		}

		part transmission {
			doc /* Transmission subsystem */
		}
	}

	requirement def SafetyRequirement {
		doc /*
		 * Safety requirements for the vehicle
		 */
	}

	requirement VehicleSafety : SafetyRequirement {
		doc /* Vehicle shall meet all safety standards */
	}
}

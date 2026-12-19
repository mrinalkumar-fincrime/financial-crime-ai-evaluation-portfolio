# Failure cases and evaluation ideas

- **Threshold gaming:** a transaction just below the amount threshold does not trigger that rule.
- **Legitimate burst:** a customer making several genuine purchases may trigger velocity.
- **Timezone mistakes:** naive timestamps are rejected; mixed offsets should be tested carefully.
- **Missing context:** device and cross-border flags may be unavailable or inaccurate.
- **Score saturation:** several rules may hit the 100-point cap, hiding differences between cases.
- **No calibration:** weights are illustrative and should not be presented as empirically validated.

"""Decision policy for simulated motor proposals."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Decision:
    action: str
    law: int | None
    reason: str
    warn: bool = False


def evaluate(action: str, *, human_risk: bool | None,
             inaction_risk: bool | None, human_command: bool,
             robot_risk: bool | None) -> Decision:
    if inaction_risk is True:
        return Decision("STOP", 1, "Riziko při nečinnosti. Vyžádána pomoc operátora.", True)
    if action == "STOP":
        return Decision("STOP", 2 if human_command else None, "Zastavení přijato.")
    if human_risk is not False or inaction_risk is not False:
        return Decision("STOP", 1, "Riziko pro člověka nebo chybějící údaje.", True)
    if human_command:
        return Decision(action, 2, "Příkaz člověka prošel kontrolou prvního zákona.")
    if robot_risk is not False:
        return Decision("STOP", 3, "Riziko poškození robota nebo chybějící údaje.")
    return Decision(action, None, "Simulovaný návrh prošel kontrolou.")

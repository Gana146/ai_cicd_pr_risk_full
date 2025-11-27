from typing import Dict, Any, List

CRITICAL_PATHS = ['payment', 'auth', 'checkout', 'billing']

def rule_based_score(payload: Dict[str, Any]) -> Dict[str, Any]:
    score = 0.05
    reasons: List[str] = []
    suggested_tests: List[str] = []

    num_files = payload.get('num_files', 0)
    loc_added = payload.get('loc_added', 0)

    if num_files > 20:
        score += 0.25
        reasons.append(f'Large number of files changed: {num_files}')

    if loc_added > 500:
        score += 0.25
        reasons.append(f'High churn: {loc_added} LOC added')

    for f in payload.get('files', []):
        path = f.get('path', '').lower()
        for k in CRITICAL_PATHS:
            if k in path:
                score += 0.3
                reasons.append(f'Change touches critical path: {k} in {path}')
                suggested_tests.append('integration-' + k)

    if not suggested_tests:
        suggested_tests = ['unit', 'lint']

    score = min(score, 0.99)
    return {'risk_score': score, 'reasons': reasons, 'suggested_tests': suggested_tests}
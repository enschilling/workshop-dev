"""Offline synthetic arithmetic example. No OCI calls, runtime app or price lookup."""
import json
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def summarize(fixture):
    totals = {policy: sum((Decimal(str(c['cost_usd'])) for c in fixture['calls'] if c['policy'] == policy), Decimal('0'))
              for policy in ('baseline', 'routed')}
    n = len(fixture['successful_cases'])
    difference = totals['baseline'] - totals['routed']
    return {
        'evidence': fixture['evidence'], 'successful_tasks_each': n,
        'baseline_usd': str(totals['baseline']), 'routed_usd': str(totals['routed']),
        'difference_usd': str(difference),
        'difference_percent': str(100 * difference / totals['baseline']) if totals['baseline'] else None,
        'monthly_tasks_assumed': fixture['monthly_tasks'],
        'projected_baseline_model_usd': str(totals['baseline'] / n * fixture['monthly_tasks']) if n else None,
        'projected_routed_model_usd': str(totals['routed'] / n * fixture['monthly_tasks']) if n else None,
        'excludes': ['infrastructure', 'database', 'network', 'retail freight'],
    }


if __name__ == '__main__':
    fixture = json.loads((ROOT / 'files/scenario/cost-example.json').read_text(encoding='utf-8'))
    print(json.dumps(summarize(fixture), indent=2))

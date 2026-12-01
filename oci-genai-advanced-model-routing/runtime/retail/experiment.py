"""Lab 4 uses the same controlled inventory error in replay and live recovery."""
import json

CASE = 'bridge-threshold'
THRESHOLDS = (0.30, 0.50)

def inventory_failure():
    return {'error': {'type': 'ConnectionRefusedError', 'message': 'Controlled fixture read failure; retry once.'},
            'retryable': True, 'controlled': True}

def replay_messages():
    return [
        {'role': 'user', 'content': 'Check inventory for shipment SH-204.'},
        {'role': 'assistant', 'content': None, 'tool_calls': [
            {'id': 'inventory', 'type': 'function', 'function': {
                'name': 'get_inventory', 'arguments': '{"sku":"TRAIL-750"}'}}]},
        {'role': 'tool', 'tool_call_id': 'inventory', 'content': json.dumps(inventory_failure())},
    ]

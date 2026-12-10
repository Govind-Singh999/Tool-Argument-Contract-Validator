"""Validate fictional tool-call arguments against a strict flat contract with required fields, primitive types and optional enums."""
import argparse
import json
import re
import hashlib
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from collections import Counter, defaultdict
import random


def schema(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError('unexpected fields')


def integer(value, low=0, high=10**12):
    if type(value) is not int or not low <= value <= high:
        raise ValueError('integer out of range')
    return value


def items(value, limit=10000):
    if not isinstance(value, list) or len(value) > limit:
        raise ValueError('expected bounded list')
    return value


def label(value):
    if not isinstance(value, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,79}', value):
        raise ValueError('invalid label')
    return value


def day(value):
    if not isinstance(value,str) or not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}',value):
        raise ValueError('invalid ISO date')
    return date.fromisoformat(value)

def run(p):
    schema(p,['contract','arguments']); contract=p['contract']; args=p['arguments']
    if not isinstance(contract,dict) or len(contract)>1000 or not isinstance(args,dict): raise ValueError('invalid contract or arguments')
    types={'string':str,'integer':int,'boolean':bool}
    for k,s in contract.items():
        label(k); schema(s,['type','required','enum'])
        if s['type'] not in types or type(s['required']) is not bool: raise ValueError('invalid specification')
        enum=items(s['enum'],1000)
        if any(type(x) is not types[s['type']] for x in enum): raise ValueError('invalid enum')
    for k in args: label(k)
    errors=[]
    for k,s in sorted(contract.items()):
        if k not in args:
            if s['required']: errors.append({'field':k,'reason':'missing'})
        elif type(args[k]) is not types[s['type']]: errors.append({'field':k,'reason':'wrong-type'})
        elif s['enum'] and args[k] not in s['enum']: errors.append({'field':k,'reason':'not-in-enum'})
    errors.extend({'field':k,'reason':'unknown'} for k in sorted(set(args)-set(contract)))
    return {'valid':not errors,'errors':errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    try:
        if not args.input.is_file():
            raise ValueError('regular file required')
        with args.input.open('rb') as handle:
            data = handle.read(2_000_001)
        if len(data) > 2_000_000:
            raise ValueError('input too large')
        print(json.dumps(run(json.loads(data)), indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, OverflowError, RecursionError) as exc:
        parser.exit(2, f'Invalid input: {type(exc).__name__}\n')


if __name__ == '__main__':
    main()

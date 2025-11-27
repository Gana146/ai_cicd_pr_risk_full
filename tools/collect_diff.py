#!/usr/bin/env python3
import argparse
import json
import os
import subprocess

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=False)

def collect_diff(out_path):
    base = os.getenv('GITHUB_BASE_REF', 'main')
    head = 'HEAD'

    run(['git', 'fetch', 'origin', base])
    diff_names = run(['git', 'diff', '--name-only', f'origin/{base}...{head}']).stdout.splitlines()

    loc_added = 0
    loc_removed = 0
    file_summaries = []
    for f in diff_names:
        if not f:
            continue
        d = run(['git', 'diff', f'origin/{base}...{head}', '--', f]).stdout.splitlines()
        a = sum(1 for line in d if line.startswith('+') and not line.startswith('+++'))
        r = sum(1 for line in d if line.startswith('-') and not line.startswith('---'))
        loc_added += a
        loc_removed += r
        file_summaries.append({'path': f, 'added': a, 'removed': r})

    payload = {
        'base': base,
        'head': head,
        'num_files': len(file_summaries),
        'loc_added': loc_added,
        'loc_removed': loc_removed,
        'files': file_summaries
    }

    with open(out_path, 'w') as fh:
        json.dump(payload, fh, indent=2)

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--out', default='/tmp/diff.json')
    args = p.parse_args()
    collect_diff(args.out)
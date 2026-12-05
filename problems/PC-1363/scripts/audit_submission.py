"""Audit statement fidelity and link a real official verdict to the exact submission.

This script does not prove the theorem or replace the comparator. It verifies
bookkeeping and checks that the official success verdict exists for this bundle.
"""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]

def main():
    solution=(ROOT/'submission/Solution.lean').read_text()
    challenge=(ROOT/'package/environment/task/files/lean/Challenge.lean').read_text()
    manifest=json.loads((ROOT/'results/submission_manifest.json').read_text())
    prefix=challenge.split('open PC001363 in\ntheorem')[0].strip()
    assert solution.startswith(prefix), 'Official definitions/import prefix differs.'
    def signature(text):
        part=text[text.index('theorem speedup_iff_threshold_midpoint'):]
        return ' '.join(part[:part.index(':= by')].split())
    assert signature(solution)==signature(challenge), 'Target declaration differs.'
    code=re.sub(r'/\-.*?\-/',' ',solution,flags=re.S)
    code=re.sub(r'--[^\n]*',' ',code)
    forbidden=r'\b(sorry|axiom|admit|native_decide|unsafe)\b|debug\.skipKernelTC|\bimport\s+Challenge\b'
    assert not re.search(forbidden,code), 'Forbidden/unproved construct in submission.'
    actual=hashlib.sha256((ROOT/'submission/Solution.lean').read_bytes()).hexdigest()
    assert actual==manifest['submission_sha256'], 'Submission changed after bundling.'
    for entry in manifest['modules']:
        assert hashlib.sha256((ROOT/'formal'/(entry['module']+'.lean')).read_bytes()).hexdigest()==entry['sha256']
    source_manifest=json.loads((ROOT/'source_manifest.json').read_text())
    expected={e['path']:e['sha256'] for e in source_manifest}
    official_files=['package/tests/verifier/check.py','package/tests/verifier/lean/Challenge.lean',
                    'package/tests/verifier/lean/lakefile.toml','package/tests/verifier/lean/lake-manifest.json',
                    'package/tests/verifier/lean/lean-toolchain']
    for rel in official_files:
        assert hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()==expected[rel], 'Official file changed: '+rel
    verdicts=[]
    for line in (ROOT/'check_output.txt').read_text().splitlines():
        try:verdicts.append(json.loads(line))
        except json.JSONDecodeError:pass
    verdict=verdicts[-1] if verdicts else None
    success=bool(verdict and verdict.get('valid') is True and verdict.get('milestone')=='L4' and verdict.get('score')==1)
    report={'statement_prefix_identical':True,'theorem_signature_identical':True,
            'no_unproved_or_forbidden_constructs':True,'bundle_hash_matches':True,
            'submission_sha256':actual,'official_checker_and_challenge_unchanged':True,'official_verdict':verdict,'official_full_target_passed':success}
    (ROOT/'results/completion_audit.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    if not success:raise SystemExit(2)

if __name__=='__main__':main()

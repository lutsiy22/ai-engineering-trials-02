"""Check every SHA-256 fingerprint from the video description against the files in this repository.

Run from the repository root:  python verify_fingerprints.py
Each file is read at the git tag where its fingerprint was recorded, and again at HEAD.
"""
import hashlib, subprocess

CHECKS = {
    # Locked 2026-12-16 04:04:50 -0500, before any model saw the task
    'lock-1': {
        'wrecking.py':      '7b70dd6f7be5e13d2db052475cace526f3fe6cf89cdb2f9648a8a89cc3b6a6e9',
        'validate.py':      'd39ef51b5f46e929e6e51fa7e105a361ee09879147748f4db327962544fdd31f',
        'score.py':         'fe758f96c79d9a725badbf1b94828977e49530f434166dd369048c08c57fe5a6',
        'run_round.py':     'b5ccbad6aedc47d12de8103d984ecd438ddcd4c414316ac02a455ac2c2f5523f',
        'prompt_round1.md': 'f4f3e9a19e7adc826bc7055d54346345a2191f1e5d1cd90f7fcb5be0280a0460',
        'prompt_round2.md': '6a804266dfec84f0357347ba99684c2cd8a424fb4f5d400ea8c2e9996545e16e',
        'models.json':      '038fd10b2313d44668fc48603cdf61bdf82c8ce46044c8eafb28d1eaa0e59038',
    },
}
CHECKS['HEAD'] = CHECKS['lock-1']   # nothing in the engine changed after the lock

ok = True
for ref, files in CHECKS.items():
    for name, want in files.items():
        data = subprocess.run(['git', 'show', f'{ref}:engine/{name}'], capture_output=True, check=True).stdout
        got = hashlib.sha256(data).hexdigest()
        good = got == want
        ok &= good
        print(f"{'OK  ' if good else 'FAIL'} {ref:6} {name:17} {got}")
print('\nAll fingerprints match.' if ok else '\nSome fingerprints do NOT match.')
raise SystemExit(0 if ok else 1)

import subprocess
import sys
import time

modules = [
    ('Module 4: Bootstrap Meta-Analysis', 'module4_meta_analysis.py'),
    ('Module 5: Thermodynamic MC Model', 'module5_thermodynamic_mc.py'),
    ('Module 6: ξ_eff Decomposition', 'module6_xi_eff.py'),
    ('Module 7: Dielectric Robustness', 'module7_dielectric.py'),
    ('Module 1: SMD Solvation', 'module1_smd_solvation.py'),
    ('Module 2: BSSE Correction', 'module2_bsse.py'),
    ('Module 3: π-Coordination', 'module3_pi_coordination.py'),
    ('Module 8: NBO Analysis', 'module8_nbo.py'),
    ('Module 9: Publication Figures', 'module9_figures.py'),
    ('Module 10: Results Summary', 'module10_summary.py'),
]

print("=" * 70)
print("MULTIVALENCY PARADOX MANUSCRIPT — FULL COMPUTATION PIPELINE")
print("=" * 70)

results = {}
total_start = time.time()

for name, script in modules:
    print(f"\n{'='*70}")
    print(f"RUNNING: {name}")
    print(f"{'='*70}")
    start = time.time()
    try:
        result = subprocess.run(
            [sys.executable, script],
            capture_output=True, text=True, timeout=300
        )
        elapsed = time.time() - start
        print(result.stdout)
        if result.stderr:
            print(f"STDERR: {result.stderr[:500]}")
        status = 'SUCCESS' if result.returncode == 0 else f'FAILED (code {result.returncode})'
        results[name] = {'status': status, 'time': f'{elapsed:.1f}s'}
        print(f"\n→ {name}: {status} ({elapsed:.1f}s)")
    except subprocess.TimeoutExpired:
        elapsed = time.time() - start
        results[name] = {'status': 'TIMEOUT', 'time': f'{elapsed:.1f}s'}
        print(f"\n→ {name}: TIMEOUT after {elapsed:.1f}s")
    except Exception as e:
        elapsed = time.time() - start
        results[name] = {'status': f'ERROR: {e}', 'time': f'{elapsed:.1f}s'}
        print(f"\n→ {name}: ERROR: {e}")

total_elapsed = time.time() - total_start
print(f"\n{'='*70}")
print(f"PIPELINE COMPLETE — Total time: {total_elapsed:.1f}s")
print(f"{'='*70}")
print("\n--- Module Status ---")
for name, res in results.items():
    icon = '✓' if res['status'] == 'SUCCESS' else '✗'
    print(f"  [{icon}] {name}: {res['status']} ({res['time']})")

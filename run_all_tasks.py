import subprocess
import sys

scripts = [
    "Task_01/task1_create_business_and_reports.py",
    "Task_02/task2_combine_and_preliminary_summary.py",
    "Task_03/task3_inspect_copy_and_explain.py",
    "Task_04/task4_clean_with_evidence.py",
    "Task_05/task5_final_summary_and_independent_check.py",
    "Task_06/task6_questions_and_change_tests.py",
    "Task_07/task7_build_evidence_package.py"
]
for script in scripts:
    print("\\n" + "=" * 65)
    print("RUNNING", script)
    result = subprocess.run([sys.executable, script])
    if result.returncode != 0:
        raise SystemExit("Stopped at " + script)
print("\\nALL SEVEN TASKS FINISHED.")

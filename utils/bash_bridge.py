
import subprocess
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def run_bash_script(script_name):
    script_path = os.path.join(BASE_DIR, "bash", script_name)

    try:
        result = subprocess.run(
            ["bash", script_path],
            cwd=BASE_DIR,
            capture_output=True,
            text=True,
            timeout=15,
            check=True
        )
        return result.stdout

    except subprocess.CalledProcessError as error:
        return f"Bash execution failed: {error.stderr}"

    except subprocess.TimeoutExpired:
        return "Error: Bash script timed out."

    except OSError as error:
        return f"System error: {error}"


if __name__ == "__main__":
    print(run_bash_script("sysinfo.sh"))

import subprocess
import sys

def main():
    checks = (['-m', 'unittest', '-v', 'test_gate'], ['incident.py'], ['qualification.py'])
    results = [subprocess.run([sys.executable, *args]).returncode for args in checks]
    return int(any(results))

if __name__ == '__main__':
    raise SystemExit(main())

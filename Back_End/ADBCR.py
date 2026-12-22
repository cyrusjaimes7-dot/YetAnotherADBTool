import subprocess

# ADBCR = Android Debug Bridge Command Runner

def RunCommand(*args: str, serial: str | None = None, timeout: float = 15.0, capture_output: bool = True) -> str:
    cmd = ["adb"]
    if serial:
        cmd.extend(["-s", serial])
    cmd.extend(args)

    result = subprocess.run(
        cmd,
        capture_output=capture_output,
        text=True,
        timeout=timeout,
        check=False,
    )

    return result.stdout.strip()
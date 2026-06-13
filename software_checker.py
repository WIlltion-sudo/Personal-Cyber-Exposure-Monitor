import subprocess

def get_installed_software():

    result = subprocess.run(
        ["dpkg", "-l"],
        capture_output=True,
        text=True
    )

    return result.stdout

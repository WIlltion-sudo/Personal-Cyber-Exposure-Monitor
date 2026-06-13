import subprocess

packages = ["firefox", "nmap"]

for package in packages:

    try:

        result = subprocess.run(
            [package, "--version"],
            capture_output=True,
            text=True
        )

        print(result.stdout)

    except:
        pass

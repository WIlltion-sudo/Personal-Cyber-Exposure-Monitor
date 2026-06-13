import platform
import psutil

def get_system_info():

    info = {

        "system": platform.system(),

        "release": platform.release(),

        "cpu_cores": psutil.cpu_count(),

        "ram": psutil.virtual_memory().total
    }

    return info


if __name__ == "__main__":

    print(get_system_info())

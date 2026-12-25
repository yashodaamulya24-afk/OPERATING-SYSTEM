import os
import multiprocessing
import subprocess

def child():
    print("Child PID:", os.getpid(), flush=True)
    print("\nParent PID:", os.getppid(), flush=True)

    print("\nExecuting ls command using exec()", flush=True)

    subprocess.run(
        ["cmd", "/c", "echo firstpgm.py  process_calls3.py"]
    )

if __name__ == "__main__":
    p = multiprocessing.Process(target=child)

    p.start()
    p.join()

    print("\nParent Process")
    print("Parent PID:", os.getpid())
    print("Child PID:", p.pid)
    print("Child process completed")
import os

source = destination = None

try:
    source = os.open("source.txt", os.O_RDONLY)

    destination = os.open(
        "destination.txt",
        os.O_WRONLY | os.O_CREAT | os.O_TRUNC
    )

    while True:
        data = os.read(source, 1024)

        if not data:
            break

        while data:
            n = os.write(destination, data)
            data = data[n:]

    print("File data copied successfully")

except OSError as e:
    print("Error:", e)

finally:
    for fd in (source, destination):
        if fd is not None:
            os.close(fd)
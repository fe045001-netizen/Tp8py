from pathlib import Path
from contextlib import contextmanager, ExitStack


class TempFileWriter:
    def __enter__(self):
        self.filepath = Path("temp1.txt")  
        self.f = self.filepath.open("w")
        return self.f

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.f.close()
        self.filepath.unlink()


@contextmanager
def temp_file():
    path = Path("temp2.txt")  
    f = path.open("w")
    try:
        yield f
    finally:
        f.close()
        path.unlink()


def multi_file_write(file_names):
    with ExitStack() as stack:
        files = [stack.enter_context(open(name, "w")) for name in file_names]
        for f in files:
            f.write("test\n")


if __name__ == "__main__":


    with TempFileWriter() as f:
        f.write("Contenu temporaire avec TempFileWriter\n")
    print("TempFileWriter exécuté et fichier supprimé.")

    with temp_file() as f:
        f.write("Contenu temporaire avec contextmanager\n")
    print("temp_file() exécuté et fichier supprimé.")

    paths = ["a.txt", "b.txt", "c.txt"]
    multi_file_write(paths)
    print("ExitStack exécuté pour plusieurs fichiers.")
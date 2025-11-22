from pathlib import Path
import csv
from datetime import datetime

class BatchProcessor:
    def __init__(self, csv_file, log_file="journal.log"):
        self.csv_file = Path(csv_file)
        self.log_file = Path(log_file)
        self.csv_f = None
        self.log_f = None

    def __enter__(self):
        self.csv_f = self.csv_file.open("r", newline="", encoding="utf-8")
        self.log_f = self.log_file.open("a", encoding="utf-8")
        self.log_f.write(f"[{datetime.now()}] Début du traitement du fichier {self.csv_file}\n")
        self.reader = csv.reader(self.csv_f)
        return self

    def process(self, transform_func=None):
        for line_number, row in enumerate(self.reader, start=1):
            result = row
            if transform_func:
                result = transform_func(row)
            print(f"Ligne {line_number}: {result}")
            self.log_f.write(f"[{datetime.now()}] Ligne {line_number} traitée: {result}\n")

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type:
            self.log_f.write(f"[{datetime.now()}] Exception: {exc_type.__name__} - {exc_value}\n")
        self.log_f.write(f"[{datetime.now()}] Fin du traitement du fichier {self.csv_file}\n")
        self.csv_f.close()
        self.log_f.close()
        return False  # propager l'exception

# -------------------------
# MAIN
# -------------------------
if __name__ == "__main__":
    # Créer le CSV s'il n'existe pas
    csv_path = Path("operations.csv")
    if not csv_path.exists():
        with csv_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Remboursement client", "350", "2025-11-19"])
            writer.writerow(["Paiement loyer", "800", "2025-11-01"])
            writer.writerow(["Facture électricité", "120", "2025-11-10"])
            writer.writerow(["Achat matériel informatique", "1500", "2025-11-18"])
  
    def transform(row):
        return " | ".join(row)

    with BatchProcessor(csv_path) as batch:
        batch.process(transform_func=transform)

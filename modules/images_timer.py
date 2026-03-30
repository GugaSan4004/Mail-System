import os
import time
from pathlib import Path
import threading

from datetime import datetime

class Clock(threading.Thread):
    def __init__(self, folder):
        super().__init__()
        self.FOLDER = folder
        self.daemon = True
        self.running = True
        self.last_execution = -1

    def run(self):
        print("> Clock for temp images has been initiated!")
        while True:
            now = datetime.now()
            weekday = now.weekday()
            if (now.hour >= 6 and weekday == 0) and self.last_execution != weekday:
                self.last_execution = weekday
                for filename in (self.FOLDER / "pictures" / "temp").iterdir():
                    if filename.is_file() and os.stat(filename).st_mtime < (time.time() - (7 * 24 * 3600)) and (ext not in filename for ext in [".docx", ".pdf"]):
                        try:
                            os.remove(filename)
                            print(
                                f"Deleted: {filename} (Modified: {datetime.fromtimestamp(os.stat(filename).st_mtime).strftime('%Y-%m-%d')})")
                        except OSError as e:
                            print(f"Error deleting {filename}: {e}")
                        
            time.sleep(60 * 60)